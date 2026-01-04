from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.image import Image
from kivy.uix.label import Label
from kivy.uix.button import Button
from camera4kivy import Preview
from kivy.utils import platform
from kivy.clock import Clock

class CameraApp(App):
    def build(self):

        self.layout = BoxLayout(orientation='vertical')
        
        # 1. Preview Widget
        self.preview = Preview(filepath_callback=self.capture_complete)
        
        # 2. UI elements to view path and image
        self.path_label = Label(text="Path will appear here", size_hint_y=None, height='40dp')
        self.captured_view = Image(source='') # Widget to show the image
        
        self.capture_btn = Button(text="Capture", size_hint_y=None, height='50dp', 
                                  on_press=lambda x: self.preview.capture_photo())

        self.layout.add_widget(self.preview)
        self.layout.add_widget(self.path_label)
        self.layout.add_widget(self.captured_view)
        self.layout.add_widget(self.capture_btn)
        return self.layout

    def capture_complete(self, path):
        # This is called when the photo is saved
        self.path_label.text = f"Saved to: {path}"
        self.captured_view.source = path
        self.captured_view.reload() # Force Kivy to reload the image from disk

    def on_start(self):
        Clock.schedule_once(lambda dt: self.ask_android_permissions(), 0)
        self.preview.connect_camera()

    def on_stop(self):
        self.preview.disconnect_camera()

    def ask_android_permissions(self):
        if platform == 'android':
            from android.permissions import request_permissions, Permission
            
            # List of required permissions
            permissions = [Permission.CAMERA, Permission.WRITE_EXTERNAL_STORAGE, Permission.READ_EXTERNAL_STORAGE, Permission.RECORD_AUDIO]         
            # On Android 13+ (API 33), specific media permissions are often needed
            # instead of general storage permissions for reading files.
            request_permissions(permissions)

if __name__ == "__main__":
    CameraApp().run()