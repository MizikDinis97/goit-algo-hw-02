from queue import Queue


queue = Queue()
request_id = 0


def generator_request():
    global request_id
    request_id += 1
    request = f"Заявка №{request_id}"
    queue.put(request)
    print(f"Створено та додано до черги: {request}")


def process_request():
    if not queue.empty():
        request = queue.get
        print(f"Обробляється: {request}")
        print(f"Завершено обробку: {request}")
    else:
        print("Черга порожня, немає заявок для обробки.")
