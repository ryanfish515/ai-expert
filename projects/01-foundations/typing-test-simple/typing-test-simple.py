import time

chars_per_word = 5
print("Welcome to the typing test!")
time.sleep(2)
print("Type the following sentence. Timer begins when sentence is shown. Press enter when complete")
time.sleep(3)
test_sentence = "I want to try a much longer sentence to test my typing speed tester. This sentence has more characters."
print(test_sentence)
time_init = time.time()
user_sentence = input("Type here: ")
err_msg = "Sentence typed incorrectly. Trying again in 3 seconds..."
while test_sentence != user_sentence:
    print(err_msg)
    time.sleep(3)
    print(test_sentence)
    time_init = time.time()
    user_sentence = input("Type here: ")
time_finish = time.time()
time_diff = time_finish - time_init
print("Time: " + str(round(time_diff, 3)) + " s")
n_words = len(test_sentence)//chars_per_word
wpm = n_words/(time_diff/60)
print("WPM: " + str(round(wpm)))