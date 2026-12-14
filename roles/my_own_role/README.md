# my_own_role

Роль для создания или обновления текстового файла с заданным содержимым на целевом хосте с использованием кастомного модуля `my_own_namespace.yandex_cloud_elk.my_own_module`.

## Требования

- Ansible >= 2.12
- Коллекция `my_own_namespace.yandex_cloud_elk` (в состав которой входит сама роль и модуль `my_own_module`)

## Переменные роли

### Defaults (`defaults/main.yml`)

| Переменная | Значение по умолчанию | Описание |
|---|---|---|
| `my_own_module_path` | `"/tmp/default_role_file.txt"` | Полный путь к создаваемому или изменяемому текстовому файлу |
| `my_own_module_content` | `"Default content from role\n"` | Текстовое содержимое, которое будет записано в файл |

## Зависимости

Внешних зависимостей от других ролей нет.

## Пример использования

```yaml
---
- name: Create file using my_own_role
  hosts: localhost
  connection: local
  gather_facts: false
  roles:
    - role: my_own_namespace.yandex_cloud_elk.my_own_role
      vars:
        my_own_module_path: "/tmp/custom_file.txt"
        my_own_module_content: "Hello from my_own_role!\n"