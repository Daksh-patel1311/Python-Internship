stud_marks = {
    "Astha": 85,
    "Bhoomi": 92,
    "Jay": 78,
    "Daksh": 96
}   

stud_marks["Kenish"] = 88   

del stud_marks["Jay"]    

additional_student_marks = {
    "Krishna": 90,
    "Gargi": 95
}

stud_marks.update(additional_student_marks)  


if "Astha" in stud_marks:
    print("Astha is in the student marks dictionary.")
else:
    print("Astha is not in the student marks dictionary.")

    
def count_word_frequency(text):
   
    words = text.split()
   
    word_freq = {}
    
    for word in words:
        word = word.lower()  
        if word in word_freq:
            word_freq[word] += 1
        else:
            word_freq[word] = 1
            
    return word_freq

text = "This is a sample text with several words. This text is just a sample."      
frequency = count_word_frequency(text)
print(frequency)


max_key = max(stud_marks, key=stud_marks.get) 

reversed_dict = {v: k for k, v in stud_marks.items()}

stud_marks["Astha"] = 90 


student_tuples = [("Hinal", 82), ("Riya", 88), ("Jay", 91)]    

student_dict_from_tuples = dict(student_tuples)     
