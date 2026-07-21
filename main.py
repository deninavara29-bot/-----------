from post import Post
from post_factions import * 

posts: list[Post] = []

global_post_id = 0 

def get_next_post_id() -> int:
    global global_post_id
    global_post_id += 1
    return global_post_id 


posts: list[Post] = []

new_post = input_post_data()
new_post.id = get_next_post_id()

add_new_post_to_end_of_list(posts, new_post)
print_posts(posts) 

is_run = True

while is_run == True:

    print("*" * 20)

    print_posts(posts)

    print("*" * 20)

    print("Меню:")

    print("*" * 20)

    print("Меню:")

    print("1. Вывести пост по ИД")
    print("2. Добавить новый пост")
    print("3. Обновить пост по ИД")
    print("4. Удалить пост по ИД")
    print("0. Выйти из программы")

    choose_action = int(input("Введите номер выбранного пункта меню: "))

    if choose_action == 1:
        pass
    elif choose_action == 2:
        pass
    elif choose_action == 3:
        pass
    elif choose_action == 4:
        pass
    elif choose_action == 0:
        pass

    print("=" * 50)
    input("Для продолжения нажмите <Enter>")
