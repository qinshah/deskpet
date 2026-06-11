import webview
import os
import threading
import http.server
import socketserver

PORT = 8765

def start_http_server(directory, port):
    os.chdir(directory)
    Handler = http.server.SimpleHTTPRequestHandler
    with socketserver.TCPServer(("", port), Handler) as httpd:
        httpd.serve_forever()

def create_pet_window():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    
    server_thread = threading.Thread(target=start_http_server, args=(current_dir, PORT), daemon=True)
    server_thread.start()
    
    url = f'http://localhost:{PORT}/pet.html'
    
    window = webview.create_window(
        title='Desktop Pet',
        url=url,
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