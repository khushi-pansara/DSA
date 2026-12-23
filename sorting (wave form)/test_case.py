from logic import wave_form
if __name__=="__main__":
    assert wave_form([1, 2, 3, 4, 5]) == [2, 1, 4, 3, 5]
    assert wave_form([5, 4, 3, 2]) == [4, 5, 2, 3]
    assert wave_form([10, 20, 30]) == [20, 10, 30]
    print("all test cases passed")