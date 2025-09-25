Como funciona:


Pressionando o botão:
Quando o botão é pressionado ou o encoder é rotacionado, a mudança de estado é verificada e somente após o tempo de debounce (50 ms) o programa processará o pressionamento.

Segurando o botão:
Quando o botão é mantido pressionado, ele ainda enviará um pulso a cada pulse_time milissegundos, simulando repetição do comando à central.


Rotary Encoder:

   VCC  ────────── 3.3V
   
   GND  ────────── GND
   
   CLK  ────────── GPIO 9
   
   DT   ────────── GPIO 8
   
   SW   ────────── GPIO 7

   

RPi Pico GPIOs (Open-Drain simulation):

   GPIO 20 ─────── Volume + para central
   
   GPIO 19 ─────── Volume - para central
   
   GPIO 18 ─────── Clique para central
   


Esquema de ligação

Para os resistores, considere usar qualquer valor. importante é que a central consiga identificar os botões simulados e eles não conflitem com os comandos do volante, caso você esteja usando em pararelo na sua instalação. Para alimentar o circuito, recomendo usar um cabo USB conectado a um dos chicotes da sua central, caso tenha disponível. Isso gerará uma tensão estável, independente da tensão da bateria variar, alimentará o circuito somente quando a central estiver em modo ON e não causará danos ao Raspberry, já que funcionará bem nos 5V.
   
<img width="842" height="300" alt="image" src="https://github.com/user-attachments/assets/f0bc0d3d-150f-46ac-bacc-67bb7a3923b2" />

