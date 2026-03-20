from deco import smart_div, outline


@smart_div
def div(a, b):
    return a / b


@outline
def display(msg):
    print(msg)


message = "IndentationError statement on line 1"
display(message)
# print(div(2, "this"))
