from machine import Pin
import utime

# Entradas do encoder
clk = Pin(9, Pin.IN, Pin.PULL_UP)
dt = Pin(8, Pin.IN, Pin.PULL_UP)
sw = Pin(7, Pin.IN, Pin.PULL_UP)
vcc = Pin(6, Pin.IN, Pin.PULL_UP)

# GPIOs de saída (open-drain simulando resistores para a central)
volume_up = Pin(20, Pin.IN)
volume_down = Pin(19, Pin.IN)
button_action = Pin(18, Pin.IN)

# LED onboard do Pico
led = Pin(25, Pin.OUT)

# Estados anteriores
last_encoder_state = (clk.value(), dt.value())
last_sw = sw.value()

# Controle de tempo
command_interval = 100  # tempo mínimo entre comandos (ms)
pulse_time = 50         # duração do pulso em ms
debounce_time = 50      # debounce para o botão (ms)
last_command_time = utime.ticks_ms()

# Fila de comandos
command_queue = []

# Variáveis de controle do botão virtual
last_button_time = 0  # Track the last time button was pressed

# Função para pressionar o botão
def press_button(pin):
    pin.init(Pin.OUT)
    pin.value(0)  # Puxa para GND simulando botão pressionado
    led.high()
    utime.sleep_ms(pulse_time)
    pin.init(Pin.IN)  # Alta impedância = botão solto
    led.low()

while True:
    now = utime.ticks_ms()

    # Envia o comando da fila se necessário
    if command_queue and utime.ticks_diff(now, last_command_time) > command_interval:
        cmd = command_queue.pop(0)
        if vcc.value() == 1:
            if cmd == "up":
                print("Enviando Volume +")
                press_button(volume_up)
            elif cmd == "down":
                print("Enviando Volume -")
                press_button(volume_down)
            elif cmd == "press":
                print("Enviando Botão")
                press_button(button_action)
            last_command_time = now
        else:
            print("VCC ausente — comando descartado:", cmd)

    # DETECÇÃO DE ROTAÇÃO (Full-step detection)
    current_state = (clk.value(), dt.value())
    if current_state != last_encoder_state:
        if last_encoder_state == (1, 0) and current_state == (0, 0):
            print("Fila: Volume - x2")
            command_queue.append("down")
            command_queue.append("down")
        elif last_encoder_state == (0, 1) and current_state == (0, 0):
            print("Fila: Volume + x2")
            command_queue.append("up")
            command_queue.append("up")
        last_encoder_state = current_state

    # DETECÇÃO DO BOTÃO
    current_sw = sw.value()

    # Debounce: Only react if button state has been stable for debounce_time
    if current_sw == 0 and last_sw == 1:
        if utime.ticks_diff(now, last_button_time) > debounce_time:
            print("Fila: Botão pressionado")
            command_queue.append("press")
            last_button_time = now  # Update last button press time

    last_sw = current_sw

    utime.sleep_ms(1)
