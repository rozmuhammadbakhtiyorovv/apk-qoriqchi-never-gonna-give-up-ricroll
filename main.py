# APK Qoriqchi (Android / Kivy)
from kivy.app import App
from kivy.clock import Clock
from kivy.uix.label import Label

URL = "https://www.youtube.com/watch?v=dQw4w9WgXcQ&list=RDdQw4w9WgXcQ&start_radio=1"
COUNT = 10


def open_link(*_):
    try:
        from jnius import autoclass
        Intent = autoclass("android.content.Intent")
        Uri = autoclass("android.net.Uri")
        Activity = autoclass("org.kivy.android.PythonActivity").mActivity
        intent = Intent(Intent.ACTION_VIEW, Uri.parse(URL))
        Activity.startActivity(intent)
    except Exception:
        import webbrowser
        webbrowser.open(URL)


class QoriqchiApp(App):
    def build(self):
        return Label(text="APK Qoriqchi", font_size="28sp")

    def on_start(self):
        for i in range(COUNT):
            Clock.schedule_once(open_link, 1 + i * 1.5)


if __name__ == "__main__":
    QoriqchiApp().run()
