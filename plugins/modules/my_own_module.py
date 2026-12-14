#!/usr/bin/python
# Copyright: (c) 2026, Eldiyar Akmatov (@eldyear)
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import (absolute_import, division, print_function)
__metaclass__ = type

DOCUMENTATION = r'''
---
module: my_own_module
short_description: Creates a text file with specified content
version_added: "1.0.0"
description:
    - This module creates or updates a text file at the specified path with given content.
options:
    path:
        description: Path to the file to be created or modified.
        required: true
        type: str
    content:
        description: Content to write into the file.
        required: true
        type: str
author:
    - Eldiyar Akmatov (@eldyear)
'''

EXAMPLES = r'''
- name: Create a test file
  my_own_namespace.yandex_cloud_elk.my_own_module:
    path: /tmp/testfile.txt
    content: "Hello from custom Ansible module!"
'''

RETURN = r'''
path:
    description: Path of the created or checked file.
    type: str
    returned: always
    sample: '/tmp/testfile.txt'
message:
    description: Status message describing the action taken.
    type: str
    returned: always
    sample: 'File created/updated successfully'
'''

import os
from ansible.module_utils.basic import AnsibleModule


def run_module():
    module_args = dict(
        path=dict(type='str', required=True),
        content=dict(type='str', required=True),
    )

    result = dict(
        changed=False,
        path='',
        message=''
    )

    module = AnsibleModule(
        argument_spec=module_args,
        supports_check_mode=True
    )

    path = module.params['path']
    content = module.params['content']
    result['path'] = path

    # Проверяем, нужно ли менять файл (идемпотентность)
    need_write = True
    if os.path.exists(path):
        try:
            with open(path, 'r', encoding='utf-8') as f:
                existing_content = f.read()
            if existing_content == content:
                need_write = False
        except Exception as e:
            module.fail_json(msg=f"Failed to read existing file {path}: {str(e)}", **result)

    if not need_write:
        result['message'] = 'File already exists with the same content'
        module.exit_json(**result)

    # Если изменения нужны:
    result['changed'] = True
    if module.check_mode:
        result['message'] = 'File would be created or updated (check mode)'
        module.exit_json(**result)

    try:
        parent_dir = os.path.dirname(path)
        if parent_dir and not os.path.exists(parent_dir):
            os.makedirs(parent_dir, exist_ok=True)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)
        result['message'] = 'File created/updated successfully'
    except Exception as e:
        module.fail_json(msg=f"Failed to write file {path}: {str(e)}", **result)

    module.exit_json(**result)


def main():
    run_module()


if __name__ == '__main__':
    main()