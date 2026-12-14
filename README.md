# Ansible Collection: my_own_namespace.yandex_cloud_elk

Коллекция содержит собственный идемпотентный Python-модуль для создания текстовых файлов и роль-обёртку для его вызова в плейбуках.

## Состав коллекции

- **Модуль (`plugins/modules/my_own_module.py`)** — создаёт или обновляет текстовый файл по заданному пути `path` с содержимым `content`. Поддерживает `check_mode` и идемпотентность (`changed: false`, если файл уже существует с идентичным текстом).
- **Роль (`roles/my_own_role`)** — запускает модуль `my_own_module`, используя переменные по умолчанию из `defaults/main.yml`.

## Установка

### Из локального `.tar.gz` архива

```bash
ansible-galaxy collection install my_own_namespace-yandex_cloud_elk-1.0.0.tar.gz
```

### Напрямую из Git-репозитория

```bash
ansible-galaxy collection install git+https://github.com/eldyear/my_own_collection.git,1.0.0
```

## Пример использования

### Вызов роли из коллекции (`site.yml`)

```yaml
---
- name: Create file using collection role
  hosts: localhost
  connection: local
  gather_facts: false
  roles:
    - role: my_own_namespace.yandex_cloud_elk.my_own_role
      vars:
        my_own_module_path: "/tmp/final_collection_test.txt"
        my_own_module_content: "Success from installed collection!\n"
```

### Прямой вызов модуля в задаче

```yaml
- name: Create a text file directly
  my_own_namespace.yandex_cloud_elk.my_own_module:
    path: /tmp/direct_test.txt
    content: "Direct module call\n"
```

## Сборка архива коллекции

```bash
ansible-galaxy collection build
```
