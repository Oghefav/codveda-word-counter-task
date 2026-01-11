
def word_counter(txt_file):
    
    special_char = ['.', '/','?', '!', '@', '#', '$', '%', '&', '*', '(', ')', '-', '\'', '\"', ',']

    try:
        with open(txt_file, 'r') as file_obj:
            contents = file_obj.read()
            items = contents
    except FileNotFoundError:
        print(F"file is not found")
    else:
        for item in items:
            if item in special_char:          
                items = items.replace(item,' ')
        words = items.split()
        for word in words:
            # Remove 's
            if len(word) == 1 and word not in ['i', 'a', 'o'] :
                words.remove(word)
        word_count = len(words)
        print(word_count)
    
word_counter('about_me.txt')