---
- name: Get Flash Info
  register: flash_list
  ios_command:
    commands:
      - "dir all-filesystem | i flash(:|-)"

- name: Extract Flash Root Name
  set_fact:
    flash_name: "{{ flash_list.stdout | regex_replace('Directory of bootflash:/', 'bootflash:') }}"

- name: Split Flash Root Name
  set_fact:
    flash_list: "{{ flash_name[0].split('\n') }}"

- name: Print Flash Name
  debug:
    msg: "{{ flash_list[0] }}"