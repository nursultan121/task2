def get_title(first_name, last_name, job):
    title = first_name + " " + last_name + " the " + job
    return title

print(get_title(input(), input(), input()))