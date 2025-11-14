from threading import Lock

scraping_queue = []
scraping_status = {}
lock = Lock()

def enqueue_scraping_task(numero):
    with lock:
        if numero not in scraping_queue:
            scraping_queue.append(numero)
            scraping_status[numero] = {"status": "en_cours", "progress": 0}

def process_scraping():
    # À lancer dans un worker externe
    while True:
        with lock:
            if not scraping_queue:
                continue
            numero = scraping_queue.pop(0)
        # Simuler scraping
        for i in range(101):
            scraping_status[numero]['progress'] = i
        # Une fois fini, marque disponible et rempli cache ici pour l'exemple
        scraping_status[numero] = {"status": "disponible", "progress": 100}
