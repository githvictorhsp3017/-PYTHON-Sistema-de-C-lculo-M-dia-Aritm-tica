from pynput import keyboard

def monitorar_teclado(monitor_finalizado):
    def on_press(key):
        pass
        
    def on_release(key):
        
        if key == keyboard.Key.esc:
            monitor_finalizado.set()
            # Para o listener
            return False

    # Coleta eventos até que o listener seja parado
    with keyboard.Listener(
            on_press=on_press,
            on_release=on_release) as listener:
        listener.join()