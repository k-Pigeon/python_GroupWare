import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QMessageBox
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon

# 모든 화면 기본 클래스
class LoginWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowIcon(QIcon("icon.ico"))
        self.setWindowTitle("Groupware")
        self.resize(400, 220)

        # ----------------------------
        # 1) UI 위젯 생성(배치 X)
        # ----------------------------
        title = QLabel("Login") # 제목 텍스트
        title.setAlignment(Qt.AlignCenter) # 수평/수직 중앙정렬
        title.setStyleSheet("font-size: 20px; font-weight: 700;")

        self.input_id = QLineEdit() # 한 줄 입력란
        self.input_id.setPlaceholderText("아이디를 입력하세요")

        self.input_pw = QLineEdit() # 한 줄 입력란
        self.input_pw.setPlaceholderText("비밀번호를 입력하세요")
        self.input_pw.setEchoMode(QLineEdit.Password)  # 비밀번호 숨김 처리

        self.btn_login = QPushButton("로그인") # 버튼

        # ----------------------------
        # 2) 레이아웃 배치 (화면 구성)
        # ----------------------------
        root = QVBoxLayout()
        root.setSpacing(20)

        root.addWidget(title)
        root.addWidget(QLabel("아이디"))
        root.addWidget(self.input_id)
        root.addWidget(QLabel("비밀번호"))
        root.addWidget(self.input_pw)
        root.addWidget(self.btn_login)

        self.setLayout(root)

        # ----------------------------
        # 3) 이벤트 연결 (버튼 클릭/엔터 입력)
        # ----------------------------
        self.btn_login.clicked.connect(self.try_login)

        # 엔터를 쳤을 때도 로그인 시도되게
        self.input_id.returnPressed.connect(self.try_login)
        self.input_pw.returnPressed.connect(self.try_login)

    # 함수.
    # 로그인을 시도했을 때 사용되는 함수
    def try_login(self):
        """
        로그인 버튼(또는 Enter)을 눌렀을 때 실행되는 로직.
        지금 단계에서는 DB가 없으므로 '테스트 계정'으로만 통과시킨다.
        """
        # text() : 순수 입력값 가져오기.
        # strip() : 앞뒤 공백 제거
        user_id = self.input_id.text().strip() # 아이디 값
        user_pw = self.input_pw.text().strip() # 비밀번호 값

        # 1) 입력값 검증 : 아이디가 비어있을 경우
        if not user_id:
            QMessageBox.warning(self, "입력 오류", "아이디를 입력하세요.")
            self.input_id.setFocus()
            return

        # 1-2) 입력값 검증 : 비밀번호가 비어있을 경우
        if not user_pw:
            QMessageBox.warning(self, "입력 오류", "비밀번호를 입력하세요.")
            self.input_pw.setFocus()
            return

        # 2) 테스트 로그인(임시)
        # 다음 단계에서 이 부분이 DB 조회로 바뀐다.
        if user_id == "admin" and user_pw == "1234":
            QMessageBox.information(self, "성공", "로그인 성공! (테스트 계정)")
            # 여기서 다음 화면으로 전환하거나 메인 창을 띄우는 방식으로 확장할 수 있음
        else:
            QMessageBox.critical(self, "실패", "아이디 또는 비밀번호가 올바르지 않습니다.")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = LoginWindow()
    win.show()
    sys.exit(app.exec())