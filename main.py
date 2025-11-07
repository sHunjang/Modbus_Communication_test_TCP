# ============================================================================
# Modbus TCP 클라이언트 (KiMons-M 방식 - 단순화)
# ============================================================================

import datetime
import pickle
import socket
import struct
import sys
import time
from add_widget import Add_HMI_Dialog, Add_Tag_Dialog
from main_ui_ui import Ui_MainWindow
from PySide6.QtCore import QDir, QObject, Qt, QThread, Signal, Slot
from PySide6.QtGui import *
from PySide6.QtWidgets import (QApplication, QFileDialog, QMainWindow, QInputDialog,
                              QPushButton, QTableWidgetItem, QTreeWidgetItem)


# ============================================================================
# 데이터 모델
# ============================================================================

class HMI:
    """HMI 정보"""
    def __init__(self, name="", ip="", port=502, timeout=10, read_mode="all"):
        self.name = name
        self.ip = ip
        self.port = port
        self.timeout = timeout
        self.tag_list = []
        self.read_mode = read_mode


class Tag:
    """태그 정보"""
    def __init__(self, name="", device_id=1, start_addr=0, quantity=1):
        self.name = name
        self.device_id = device_id
        self.start_addr = start_addr
        self.quantity = quantity
        self.values = {}


# ============================================================================
# Modbus TCP Raw 클라이언트
# ============================================================================

class RawModbusTCPClient:
    """Raw Modbus TCP 소켓 클라이언트"""
    
    def __init__(self, host, port, timeout=10):
        self.host = host
        self.port = port
        self.timeout = timeout
        self.sock = None
        self.transaction_id = 0
    
    def connect(self):
        """연결"""
        try:
            self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.sock.settimeout(self.timeout)
            self.sock.connect((self.host, self.port))
            return True
        except:
            return False
    
    def disconnect(self):
        """연결 해제"""
        try:
            if self.sock:
                self.sock.close()
                self.sock = None
        except:
            pass
    
    def is_connected(self):
        """연결 상태"""
        return self.sock is not None
    
    def read_holding_registers(self, start_addr, quantity, unit_id=1):
        """레지스터 읽기 (Function Code 03)"""
        try:
            # Transaction ID 증가
            self.transaction_id = (self.transaction_id + 1) & 0xFFFF
            
            # MBAP 헤더 구성
            mbap_header = struct.pack('>HHHB',
                self.transaction_id,  # Transaction ID
                0,                    # Protocol ID
                6,                    # Length (Unit ID + Function Code + Start Address + Quantity)
                unit_id               # Unit ID
            )
            
            # PDU 구성
            pdu = struct.pack('>BHH',
                0x03,                 # Function Code: Read Holding Registers
                start_addr,           # Starting Address
                quantity              # Quantity of Registers
            )
            
            request = mbap_header + pdu
            
            # 요청 전송
            self.sock.sendall(request)
            
            # 응답 수신
            response = self.sock.recv(1024)
            
            # 응답 파싱
            if len(response) < 9:
                return None
            
            # MBAP 헤더 파싱
            resp_trans_id, resp_proto_id, resp_length = struct.unpack('>HHH', response[0:6])
            resp_unit_id = response[6]
            resp_func_code = response[7]
            byte_count = response[8]
            
            # Function Code 확인
            if resp_func_code != 0x03:
                return None
            
            # 예상 응답 길이 확인
            expected_length = 9 + byte_count
            if len(response) < expected_length:
                return None
            
            # 레지스터 데이터 추출
            registers = []
            for i in range(quantity):
                offset = 9 + (i * 2)
                if offset + 1 < len(response):
                    reg_value = struct.unpack('>H', response[offset:offset+2])[0]
                    registers.append(reg_value)
            
            return registers if len(registers) == quantity else None
        
        except socket.timeout:
            return None
        except Exception as e:
            return None


# ============================================================================
# 통신 스레드
# ============================================================================

class com_thread(QThread):
    """Modbus TCP 통신 스레드"""
    
    received_msg = Signal(object, bool)
    log = Signal(str, bool)

    def __init__(self):
        super().__init__()
        self.HMI_list = []
        self.interval = 1
        self.working = True
        self.connections = {}

    def run(self):
        """메인 루프"""
        self.working = True
        while self.working:
            try:
                for hmi_idx, hmi in enumerate(self.HMI_list):
                    connection_key = f"{hmi.ip}:{hmi.port}"
                    
                    # 연결 생성
                    if connection_key not in self.connections:
                        client = RawModbusTCPClient(hmi.ip, hmi.port, hmi.timeout)
                        if client.connect():
                            self.connections[connection_key] = client
                            self.log.emit(
                                f"[연결 생성] {hmi.name} ({hmi.ip}:{hmi.port}) [{hmi.read_mode}]",
                                True
                            )
                        else:
                            self.log.emit(
                                f"[연결 실패] {hmi.name} ({hmi.ip}:{hmi.port})",
                                False
                            )
                            continue
                    
                    client = self.connections[connection_key]
                    
                    # 연결 상태 체크
                    if not client.is_connected():
                        self.log.emit(
                            f"[재연결] {hmi.name} (연결 끊김)",
                            True
                        )
                        if not client.connect():
                            self.log.emit(
                                f"[재연결 실패] {hmi.name}",
                                False
                            )
                            del self.connections[connection_key]
                            continue
                    
                    # ★ 모드에 따라 읽기
                    if hmi.read_mode == "all":
                        # 전체 읽기: 3상4선 자동
                        self._read_3p4w_data(hmi_idx, hmi, client)
                    else:  # "select"
                        # 선택 읽기: 사용자 태그만
                        for tag_idx, tag in enumerate(hmi.tag_list):
                            self._read_tag(hmi_idx, hmi, client, tag_idx, tag)
                    
                    time.sleep(self.interval)

            except Exception as e:
                self.log.emit(f"[스레드 오류] {str(e)}", False)
                time.sleep(1)
        
        for conn in self.connections.values():
            conn.disconnect()

    def _read_3p4w_data(self, hmi_idx, hmi, client):
        """3상4선 데이터 자동 읽기 (전체 모드)"""
        data_map = {
            "전압-L1": (0x0024, 1, ["L1"]),
            "전압-L2": (0x0026, 1, ["L2"]),
            "전압-L3": (0x0028, 1, ["L3"]),
            "전류-L1": (0x0006, 1, ["L1"]),
            "전류-L2": (0x0008, 1, ["L2"]),
            "전류-L3": (0x000A, 1, ["L3"]),
            "유효전력-L1": (0x000C, 1, ["L1"]),
            "유효전력-L2": (0x000E, 1, ["L2"]),
            "유효전력-L3": (0x0010, 1, ["L3"]),
            "전력량-L1": (0x0420, 1, ["L1"]),
            "전력량-L2": (0x0422, 1, ["L2"]),
            "전력량-L3": (0x0424, 1, ["L3"]),
            "전체전력량": (0x0404, 2, ["전체"]),
        }
        
        for group_name, (start_addr, qty, phase_names) in data_map.items():
            try:
                time.sleep(0.05)
                
                unit_id = 128
                func_code = 0x03
                addr_hi = (start_addr >> 8) & 0xFF
                addr_lo = start_addr & 0xFF
                qty_hi = (qty >> 8) & 0xFF
                qty_lo = qty & 0xFF
                
                req_log = f"{unit_id:02x} {func_code:02x} {addr_hi:02x} {addr_lo:02x} {qty_hi:02x} {qty_lo:02x}".upper()
                self.log.emit(
                    f"[요청 TX] {hmi.name}/{group_name}: {req_log}",
                    True
                )
                
                regs = client.read_holding_registers(start_addr, qty, unit_id)
                
                if regs is not None:
                    byte_count = len(regs) * 2
                    resp_log = f"{unit_id:02x} {func_code:02x} {byte_count:02x}"
                    for reg in regs:
                        resp_log += f" {(reg >> 8) & 0xFF:02x} {reg & 0xFF:02x}"
                    
                    self.log.emit(
                        f"[응답 RX] {hmi.name}/{group_name}: {resp_log.upper()}",
                        True
                    )
                    
                    if qty == 1:
                        value_str = f"{phase_names[0]}=0x{regs[0]:04x}"
                    else:
                        value_str = ", ".join([f"{phase_names[i]}=0x{regs[i]:04x}" for i in range(len(regs))])
                    
                    self.log.emit(
                        f"[데이터] {hmi.name}/{group_name}: {value_str}",
                        True
                    )
                else:
                    self.log.emit(
                        f"[실패] {hmi.name}/{group_name} (addr=0x{start_addr:04x})",
                        False
                    )
            
            except Exception as e:
                self.log.emit(
                    f"[오류] {hmi.name}/{group_name}: {str(e)}",
                    False
                )

    def _read_tag(self, hmi_idx, hmi, client, tag_idx, tag):
        """사용자 태그 읽기 (선택 모드)"""
        try:
            time.sleep(0.05)
            
            unit_id = tag.device_id
            func_code = 0x03
            addr_hi = (tag.start_addr >> 8) & 0xFF
            addr_lo = tag.start_addr & 0xFF
            qty_hi = (tag.quantity >> 8) & 0xFF
            qty_lo = tag.quantity & 0xFF
            
            req_log = f"{unit_id:02x} {func_code:02x} {addr_hi:02x} {addr_lo:02x} {qty_hi:02x} {qty_lo:02x}".upper()
            self.log.emit(
                f"[요청 TX] {hmi.name}/{tag.name}: {req_log}",
                True
            )
            
            regs = client.read_holding_registers(tag.start_addr, tag.quantity, tag.device_id)
            
            if regs is not None:
                tag.values['raw'] = regs
                self.received_msg.emit((hmi_idx, tag_idx), True)
                
                byte_count = len(regs) * 2
                resp_log = f"{unit_id:02x} {func_code:02x} {byte_count:02x}"
                for reg in regs:
                    resp_log += f" {(reg >> 8) & 0xFF:02x} {reg & 0xFF:02x}"
                
                self.log.emit(
                    f"[응답 RX] {hmi.name}/{tag.name}: {resp_log.upper()}",
                    True
                )
                
                values_str = ", ".join([f"0x{v:04x}" for v in regs])
                self.log.emit(
                    f"[데이터] {hmi.name}/{tag.name}: [{values_str}]",
                    True
                )
            else:
                self.log.emit(
                    f"[실패] {hmi.name}/{tag.name} (addr=0x{tag.start_addr:04x})",
                    False
                )
                self.received_msg.emit((hmi_idx, tag_idx), False)
                
                client.disconnect()
                del self.connections[f"{hmi.ip}:{hmi.port}"]
        
        except Exception as e:
            self.log.emit(
                f"[오류] {hmi.name}/{tag.name}: {str(e)}",
                False
            )
            self.received_msg.emit((hmi_idx, tag_idx), False)
            
            connection_key = f"{hmi.ip}:{hmi.port}"
            if connection_key in self.connections:
                self.connections[connection_key].disconnect()
                del self.connections[connection_key]

    def stop(self):
        """스레드 중지"""
        self.working = False



# ============================================================================
# 메인 윈도우
# ============================================================================

class MainWindow(QMainWindow, Ui_MainWindow):
    """Modbus TCP 클라이언트 GUI"""

    def __init__(self):
        super().__init__()
        self.setupUi(self)
        
        self.worker = com_thread()
        self.worker.received_msg.connect(self.on_receive_msg)
        self.worker.log.connect(self.on_log)
        
        self.add_hmi_btn.clicked.connect(self.on_add_hmi)
        self.add_tag_btn.clicked.connect(self.on_add_tag)  # ★ 선택 모드에서만 사용
        self.delete_device_btn.clicked.connect(self.on_delete_device)
        self.comm_btn.clicked.connect(self.on_toggle_communication)
        self.save_btn.clicked.connect(self.on_save_config)
        self.load_btn.clicked.connect(self.on_load_config)
        
        self.comm_interval_combo.valueChanged.connect(self.on_interval_changed)
        self.device_list_treewidget.itemSelectionChanged.connect(self.on_tree_selection_changed)
        
        self.comm_btn.setCheckable(True)
        self.comm_btn.setText("시작")
        
        self.show()

    def on_add_hmi(self):
        """HMI 추가 - 모드 선택 포함"""
        dialog = Add_HMI_Dialog(self)
        if dialog.exec():
            name = dialog.device_name_line.text().strip()
            ip = dialog.ip_line.text().strip()
            port_text = dialog.port_line.text().strip()
            timeout = int(dialog.timeout_spinbox.value())
            
            if not name or not ip:
                self.on_log("[경고] 이름과 IP를 입력하세요", False)
                return
            
            try:
                port = int(port_text)
            except:
                self.on_log("[경고] 포트는 숫자입니다", False)
                return
            
            # ★ Step 3-1: 모드 선택 다이얼로그
            modes = ["전체 읽기 (3상4선 자동)", "선택 읽기 (태그만)"]
            mode, ok = QInputDialog.getItem(
                self, 
                "읽기 모드 선택",
                "읽기 모드를 선택하세요:\n\n"
                "• 전체 읽기: 3상4선 모든 데이터 자동 수집\n"
                "• 선택 읽기: 사용자가 추가한 태그만 수집",
                modes, 
                0,  # 기본값: 첫 번째 (전체 읽기)
                False
            )
            
            if not ok:
                self.on_log("[취소] HMI 추가 취소됨", False)
                return
            
            # ★ Step 3-2: 모드 문자열 변환
            read_mode = "all" if "전체" in mode else "select"
            mode_display = "📊 전체 읽기" if read_mode == "all" else "🎯 선택 읽기"
            
            # ★ Step 3-3: HMI 객체 생성 (모드 포함)
            new_hmi = HMI(
                name=name, 
                ip=ip, 
                port=port, 
                timeout=timeout, 
                read_mode=read_mode  # ★ 모드 저장!
            )
            self.worker.HMI_list.append(new_hmi)
            
            # ★ Step 3-4: 트리 위젯에 추가 (모드 표시)
            item = QTreeWidgetItem([f"{name} ({mode_display})"])
            item.setData(0, Qt.UserRole, ('HMI', len(self.worker.HMI_list) - 1))
            self.device_list_treewidget.addTopLevelItem(item)
            
            # ★ Step 3-5: 로그 출력
            self.on_log(
                f"[추가] HMI '{name}' ({ip}:{port}) - {mode_display}",
                True
            )
            
            # ★ Step 3-6: 선택 모드인 경우 안내 메시지
            if read_mode == "select":
                self.on_log(
                    f"[정보] '{name}'은 선택 읽기 모드입니다. 태그를 추가해주세요.",
                    True
                )

    def on_add_tag(self):
        """태그 추가 - 선택 모드 HMI에만 사용"""
        selected_item = self.device_list_treewidget.currentItem()
        if not selected_item:
            self.on_log("[경고] HMI를 선택하세요", False)
            return

        item_data = selected_item.data(0, Qt.UserRole)
        if not item_data or item_data[0] != 'HMI':
            self.on_log("[경고] HMI를 선택하세요", False)
            return

        hmi_idx = item_data[1]
        hmi = self.worker.HMI_list[hmi_idx]
        
        # ★ Step 3-7: 선택 모드인지 확인
        if hmi.read_mode == "all":
            self.on_log(
                f"[경고] '{hmi.name}'은 전체 읽기 모드입니다.\n"
                f"태그 추가가 필요 없습니다!",
                False
            )
            return
        
        dialog = Add_Tag_Dialog(self)
        
        if dialog.exec():
            name = dialog.tag_name_line.text().strip()
            unit_id_text = dialog.tag_unit_id_line.text().strip()
            
            if not name:
                self.on_log("[경고] 태그 이름을 입력하세요", False)
                return
            
            try:
                device_id = int(unit_id_text)
            except:
                self.on_log("[경고] Unit ID는 숫자입니다", False)
                return
            
            # 주소 입력
            addr_text, ok = QInputDialog.getText(
                self, "시작 주소", 
                "시작 주소 (16진수):\n"
                "  예: 0x0024, 0x0050, 0x0100",
                text="0x0024"
            )
            if not ok:
                return
            
            try:
                if addr_text.startswith('0x') or addr_text.startswith('0X'):
                    start_addr = int(addr_text, 16)
                else:
                    start_addr = int(addr_text)
            except:
                self.on_log("[경고] 주소를 확인하세요", False)
                return
            
            # 개수 입력
            qty_text, ok = QInputDialog.getText(
                self, "개수", 
                "읽을 레지스터 개수 (1~10):",
                text="1"
            )
            if not ok:
                return
            
            try:
                quantity = int(qty_text)
                if quantity <= 0 or quantity > 10:
                    self.on_log("[경고] 개수는 1~10 사이여야 합니다", False)
                    return
            except:
                self.on_log("[경고] 개수를 확인하세요", False)
                return
            
            # ★ Step 3-8: 태그 생성 및 추가
            new_tag = Tag(
                name=name, 
                device_id=device_id, 
                start_addr=start_addr, 
                quantity=quantity
            )
            hmi.tag_list.append(new_tag)
            
            child_item = QTreeWidgetItem([f"  ├─ {name}"])
            child_item.setData(0, Qt.UserRole, ('TAG', hmi_idx, len(hmi.tag_list) - 1))
            selected_item.addChild(child_item)
            
            self.on_log(
                f"[추가] 태그 '{name}' "
                f"(Unit={device_id}, addr=0x{start_addr:04x}, qty={quantity})",
                True
            )

    def on_delete_device(self):
        """삭제"""
        selected_item = self.device_list_treewidget.currentItem()
        if not selected_item:
            self.on_log("[경고] 항목을 선택하세요", False)
            return

        item_data = selected_item.data(0, Qt.UserRole)
        if not item_data:
            return

        if item_data[0] == 'HMI':
            hmi_idx = item_data[1]
            hmi_name = self.worker.HMI_list[hmi_idx].name
            del self.worker.HMI_list[hmi_idx]
            index = self.device_list_treewidget.indexOfTopLevelItem(selected_item)
            self.device_list_treewidget.takeTopLevelItem(index)
            self.on_log(f"[삭제] HMI '{hmi_name}'", True)

        elif item_data[0] == 'TAG':
            hmi_idx, tag_idx = item_data[1], item_data[2]
            tag_name = self.worker.HMI_list[hmi_idx].tag_list[tag_idx].name
            del self.worker.HMI_list[hmi_idx].tag_list[tag_idx]
            parent = selected_item.parent()
            index = parent.indexOfChild(selected_item)
            parent.removeChild(selected_item)
            self.on_log(f"[삭제] 태그 '{tag_name}'", True)

    def on_toggle_communication(self):
        """통신 시작/중지"""
        if self.comm_btn.isChecked():
            if not self.worker.isRunning():
                self.worker.start()
            self.comm_btn.setText("중지")
            self.on_log("[시작] 통신 시작", True)
        else:
            self.worker.stop()
            self.worker.wait()
            self.comm_btn.setText("시작")
            self.on_log("[중지] 통신 중지", True)

    def on_interval_changed(self, value):
        """간격 변경"""
        self.worker.interval = value
        self.on_log(f"[설정] 간격: {value}초", True)

    def on_tree_selection_changed(self):
        """트리 선택 변경 - 모드에 따라 태그 버튼 활성화"""
        selected_item = self.device_list_treewidget.currentItem()
        if selected_item:
            item_data = selected_item.data(0, Qt.UserRole)
            if item_data and item_data[0] == 'HMI':
                hmi = self.worker.HMI_list[item_data[1]]
                # ★ 선택 모드일 때만 태그 버튼 활성화
                self.add_tag_btn.setEnabled(hmi.read_mode == "select")
            else:
                self.add_tag_btn.setEnabled(False)
        else:
            self.add_tag_btn.setEnabled(False)

    def on_save_config(self):
        """설정 저장"""
        filename, _ = QFileDialog.getSaveFileName(self, "저장", "", "Config (*.pkl)")
        if filename:
            try:
                with open(filename, 'wb') as f:
                    pickle.dump(self.worker.HMI_list, f)
                self.on_log("[저장] 완료", True)
            except Exception as e:
                self.on_log(f"[오류] {str(e)}", False)

    def on_load_config(self):
        """설정 로드"""
        filename, _ = QFileDialog.getOpenFileName(self, "열기", "", "Config (*.pkl)")
        if filename:
            try:
                with open(filename, 'rb') as f:
                    self.worker.HMI_list = pickle.load(f)
                
                self.device_list_treewidget.clear()
                for hmi_idx, hmi in enumerate(self.worker.HMI_list):
                    mode_display = "📊 전체" if hmi.read_mode == "all" else "🎯 선택"
                    hmi_item = QTreeWidgetItem([f"{hmi.name} ({mode_display})"])
                    hmi_item.setData(0, Qt.UserRole, ('HMI', hmi_idx))
                    
                    # ★ 선택 모드인 경우만 태그 표시
                    if hmi.read_mode == "select":
                        for tag_idx, tag in enumerate(hmi.tag_list):
                            tag_item = QTreeWidgetItem([f"  ├─ {tag.name}"])
                            tag_item.setData(0, Qt.UserRole, ('TAG', hmi_idx, tag_idx))
                            hmi_item.addChild(tag_item)
                    
                    self.device_list_treewidget.addTopLevelItem(hmi_item)
                
                self.on_log("[로드] 완료", True)
            except Exception as e:
                self.on_log(f"[오류] {str(e)}", False)

    @Slot(object, bool)
    def on_receive_msg(self, indices, success):
        """메시지 수신 - 선택 모드 태그만 처리"""
        try:
            hmi_idx, tag_idx = indices
            hmi_item = self.device_list_treewidget.topLevelItem(hmi_idx)
            if hmi_item and tag_idx < hmi_item.childCount():
                tag_item = hmi_item.child(tag_idx)
                if success:
                    tag_item.setBackground(0, QColor(0, 255, 0))
                else:
                    tag_item.setBackground(0, QColor(255, 0, 0))
        except:
            pass

    @Slot(str, bool)
    def on_log(self, message, success):
        """로그"""
        timestamp = datetime.datetime.now().strftime("[%H:%M:%S]")
        self.log_text_edit.appendPlainText(f"{timestamp} {message}")
        scrollbar = self.log_text_edit.verticalScrollBar()
        scrollbar.setValue(scrollbar.maximum())



if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    sys.exit(app.exec())
