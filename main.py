import webview
import os

def create_pet_window():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    html_path = 'file://' + os.path.join(current_dir, 'pet.html')
    
    window = webview.create_window(
        title='Desktop Pet',
        url=html_path,
        width=400,
        height=400,
        resizable=False,
        fullscreen=False,
        frameless=True,
        on_top=True,
        # transparent=True
    )
    
    webview.start()

if __name__ == '__main__':
    create_pet_window()