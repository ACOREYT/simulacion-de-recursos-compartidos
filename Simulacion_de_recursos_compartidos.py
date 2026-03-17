import threading
import time
import random

# Variable que representa los recursos compartidos
recursos_compartido = 0
# Mutex para proteger el acceso a los recursos compartidos
mutex = threading.Lock()

semaforo = threading.Semaphore(2)  # Permite que solo 2 hilos accedan a los recursos compartidos al mismo tiempo

def hilo_trabajador(id):
    global recursos_compartido
    while True:
        # Simula el trabajo del hilo
        time.sleep(random.uniform(0.5, 1.5))
        
        # Adquiere el semáforo antes de acceder a los recursos compartidos
        semaforo.acquire()
        
        # Adquiere el mutex para proteger el acceso a los recursos compartidos
        mutex.acquire()
        try:
            # Accede a los recursos compartidos
            recursos_compartido += 1
            print(f"Hilo {id} ha accedido a los recursos compartidos. Valor actual: {recursos_compartido}")
        finally:
            # Libera el mutex después de acceder a los recursos compartidos
            mutex.release()
            # Libera el semáforo para permitir que otros hilos accedan a los recursos compartidos
            semaforo.release()
# Crear y lanzar los hilos trabajadores
hilos = []
for i in range(5):
    hilo = threading.Thread(target=hilo_trabajador, args=(i,))
    hilos.append(hilo)
    hilo.start()
# Esperar a que los hilos terminen (en este caso, los hilos se ejecutan indefinidamente, por lo que no se unirá a ellos)
# for hilo in hilos:
#     hilo.join()
