# Gestion d'une file d'attente (ex: Redis, en attendant un vrai service scraping)

scraping_queue = []

def add_to_queue(numero, priority='normal'):
    if priority == 'high':
        scraping_queue.insert(0, numero)
    else:
        scraping_queue.append(numero)

def get_status(numero):
    if numero in scraping_queue:
        return {"status": "en_cours", "progression": 25}
    return {"status": "non_trouve"}
