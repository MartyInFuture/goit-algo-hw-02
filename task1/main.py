from queue import Queue
from uuid import uuid4

QUEUE_LIMIT = 5
COMMAND_CLOSE = 'close'
COMMAND_EXIT = 'exit'
COMMAND_BYE = 'bye'
COMMAND_HELP = 'help'
COMMAND_GEN = 'gen_r'
COMMAND_PROC = 'proc_r'
COMMAND_SHOW = 'show_q'

class Request():
    def __init__(self, requestMessage):
        self.id = uuid4()
        self.message = requestMessage


q = Queue(maxsize=QUEUE_LIMIT)

def generate_request(requestMessage: str):
    if q.full():
        print('queue is full, precess any request first')
    else:
        q.put(requestMessage)
        print(f"'{requestMessage}' request added successfully!")

def process_request():
    if q.empty():
        print('queue is empty, add any request first')
    else:
        request_to_process = q.get()
        print(f"Request with id {request_to_process.id} and message {request_to_process.message} processed successfully")


def show_queue():
    if q.empty():
        print('queue is empty, add any request first')
    else:
        print(' -> '.join(list(q.queue)))
    

def main():
    commands = {
        "commands_to_close": [COMMAND_CLOSE, COMMAND_EXIT, COMMAND_BYE],
        "help_command": [COMMAND_HELP],
        "main_commands": [COMMAND_GEN, COMMAND_PROC, COMMAND_SHOW]
    }

    while True:
        user_input = input("Enter a command: ")

        if user_input.lower() in commands['commands_to_close']:
            print('Goodbye!')
            exit(0)
        elif user_input.lower() == COMMAND_GEN:
            request_message_input = input("Enter request message: ")
            generate_request(request_message_input)
        elif user_input.lower() == COMMAND_PROC:
            process_request()
        elif user_input.lower() == COMMAND_SHOW:
            show_queue()
        elif user_input.lower() == COMMAND_HELP:
            print()
        else: 
            print(f"Sorry, i don't understand '{user_input}'. Please try again or type 'help'")


if __name__ == '__main__':
    main()