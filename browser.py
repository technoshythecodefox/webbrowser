import sys
from PyQt6.QtCore import QUrl
from PyQt6.QtGui import QAction
from PyQt6.QtWebEngineWidgets import QWebEngineView
from PyQt6.QtWidgets import QApplication, QLineEdit, QMainWindow, QToolBar


class Browser(QMainWindow):

  def __init__(self):
    super().__init__()
    self.setWindowTitle("My Python Browser")
    self.resize(1024, 768)

    # Set up the web engine view
    self.browser = QWebEngineView()
    self.browser.setUrl(QUrl("https://google.com"))
    self.setCentralWidget(self.browser)

    # Create a navigation toolbar
    nav_bar = QToolBar("Navigation")
    self.addToolBar(nav_bar)

    # Back button
    back_btn = QAction("Back", self)
    back_btn.triggered.connect(self.browser.back)
    nav_bar.addAction(back_btn)

    # Forward button
    forward_btn = QAction("Forward", self)
    forward_btn.triggered.connect(self.browser.forward)
    nav_bar.addAction(forward_btn)

    # Reload button
    reload_btn = QAction("Reload", self)
    reload_btn.triggered.connect(self.browser.reload)
    nav_bar.addAction(reload_btn)

    # URL address bar
    self.url_bar = QLineEdit()
    self.url_bar.returnPressed.connect(self.navigate_to_url)
    nav_bar.addWidget(self.url_bar)

    # Keep the URL bar synced as you click links
    self.browser.urlChanged.connect(self.update_url)

  def navigate_to_url(self):
    url = self.url_bar.text()
    if not url.startswith(("http://", "https://")):
      url = "https://" + url
    self.browser.setUrl(QUrl(url))

  def update_url(self, q):
    self.url_bar.setText(q.toString())


app = QApplication(sys.argv)
window = Browser()
window.show()
sys.exit(app.exec())
