import webview

APP_URL = "https://chatbot-sql-puanlama-nscvmjabumqjgyt4bvbybb.streamlit.app"

if __name__ == "__main__":
    webview.create_window(
        title="AI Değerlendirme ve Mentor Portalı",
        url=APP_URL,
        width=1400,
        height=900,
        min_size=(1000, 700),
    )

    webview.start()