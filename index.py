import sys
from threading import Thread

# ✅ PySide6 = Qt 기반 GUI 라이브러리
#   - QWidget: 화면(페이지) 단위 위젯
#   - QMainWindow: 메뉴바/툴바/중앙 위젯 등 "앱 틀"을 제공하는 메인 창
#   - QStackedWidget: 여러 페이지를 쌓아두고 하나만 보여주는 화면 전환용 컨테이너
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QLabel,
    QMenuBar, QMenu, QStackedWidget, QWidget, QVBoxLayout, QPushButton,
    QLineEdit, QMessageBox, QComboBox
)

from PySide6.QtGui import QIcon

# ✅ Qt 앱 시작에 필수
#   - QApplication은 이벤트 루프(클릭, 키보드 입력 등)를 관리함
#   - sys.argv를 넘겨주면 Qt 옵션/인자 처리도 가능
app = QApplication(sys.argv)

# ✅ 메인 윈도우(앱 전체 프레임)
window = QMainWindow()

# ✅ 중앙 영역(페이지가 바뀌는 메인 구역)
stack = QStackedWidget()

# ✅ QMainWindow의 중앙 위젯(가장 핵심 화면 영역)에 stack을 배치
window.setCentralWidget(stack)

# ✅ 창 제목/아이콘/크기 설정 (앱의 정체성, 배포 시 완성도 요소)
window.setWindowTitle("Groupware")
window.setWindowIcon(QIcon("icon.ico"))
window.resize(1000, 600)

# ✅ 메뉴바 생성
#   - window.menuBar()는 QMainWindow 전용 메뉴바 생성 함수
menubar = window.menuBar()

# ===== 상단 카테고리(메뉴) 생성 =====
menu_system = menubar.addMenu("시스템")      # 1번 카테고리
menu_employee = menubar.addMenu("직원관리")  # 2번 카테고리
menu_inventory = menubar.addMenu("재고관리") # 3번 카테고리
menu_auto = menubar.addMenu("자동화")        # 4번 카테고리

action_main = menu_system.addAction("사용자 프로필")

action_emp = menu_employee.addAction("직원 목록")

action_inv = menu_inventory.addAction("재고 목록")

action_excel = menu_auto.addAction("엑셀 자동화")



# ✅ 단순 텍스트 페이지만 빠르게 만들기 위한 헬퍼 함수
#   - 초기 프로토타입에서 페이지 뼈대만 빨리 찍어두고 기능은 나중에 붙일 때 유용
def create_page(text):
    page = QWidget()
    layout = QVBoxLayout()
    layout.addWidget(QLabel(text))
    page.setLayout(layout)
    return page



# ===== 페이지 생성 =====
page_main = create_page("메인 대시보드")
page_employee = create_page("직원관리 화면")
page_inventory = create_page("재고관리 화면")
page_auto_excel = create_page("엑셀 자동화 화면")


# ===== stack(화면 전환 컨테이너)에 페이지 등록 =====
stack.addWidget(page_main)
stack.addWidget(page_employee)
stack.addWidget(page_inventory)
stack.addWidget(page_auto_excel)


# ===== 메뉴 클릭 → 페이지 전환 연결 =====
# ✅ lambda를 쓰는 이유:
#   - triggered.connect()에는 "호출 가능한 함수"를 넣어야 하는데
#   - stack.setCurrentWidget(page_employee)를 즉시 실행하면 안됨 (연결 시점에 실행돼버림)
#   - 그래서 "클릭할 때 실행되도록" lambda로 감싸줌
action_emp.triggered.connect(lambda: stack.setCurrentWidget(page_employee))
action_inv.triggered.connect(lambda: stack.setCurrentWidget(page_inventory))
action_excel.triggered.connect(lambda: stack.setCurrentWidget(page_auto_excel))


# ✅ 앱 실행 시 처음 보여줄 페이지
stack.setCurrentWidget(page_main)

# ✅ 창 띄우기
window.show()

# ✅ 이벤트 루프 시작 (GUI 앱의 심장)
#   - 사용자가 창을 닫을 때까지 실행됨
sys.exit(app.exec())