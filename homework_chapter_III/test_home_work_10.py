class TestLenString:
    def test_len_string(self):
        lenStr = 15
        phrase = input("Set a phrase: ")
        assert lenStr >= len(phrase), f"{lenStr} should be less than {len(phrase)}"