def parse_input(user_input):
    cmd, *args = user_input.split() 
    cmd = cmd.lower()
    return cmd, *args