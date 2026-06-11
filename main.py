import webview
import os
import sys

def create_pet_window():
    # # macOS 隐藏 Dock 图标
    # if sys.platform == 'darwin':
    #     try:
    #         from AppKit import NSApplication, NSApplicationActivationPolicyAccessory
    #         NSApplication.sharedApplication().setActivationPolicy_(NSApplicationActivationPolicyAccessory)
    #     except ImportError:
    #         pass
    
    current_dir = os.path.dirname(os.path.abspath(__file__))
    html_path = 'file://' + os.path.join(current_dir, 'pet.html')
    
    window = webview.create_window(
        title='Desktop Pet',
        url=html_path,
        width=300,
        height=300,
        resizable=False,
        fullscreen=False,
        frameless=True,
        on_top=True,
        transparent=True
    )
    
    webview.start()

if __name__ == '__main__':
    create_pet_window()