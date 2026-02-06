import string

import uvicorn


def main():
    """
    The main entry point of the program.

    """
    uvicorn.run("cceval.apicceval:app",
                host='0.0.0.0', port=8000, log_level="info", reload=True, workers=1)

    tp0=("tuple", ["sdf", "d", "e", "w", "q", "c"])
    st={"sdf", "", "e", "w"}
    (a, b, c, d)=st
    print(a, b, c, d)

    print()
    s1 = 'Q A Where are the snows of yesteryear?'
    sorted(s1.split())
    s2=s1.split()
    s2.sort(reverse=True)
    print()

    # print("The main entry point of the program.")
    # print(mysplit("To be or not to be, that is the question"))
    # print(mysplit("To be or not to be,that is the question"))
    # print(mysplit("   "))
    # print(mysplit(" abc "))
    # print(mysplit(""))
    print(type(""))
    assert mysplit("To be or not to be, that is the question") == ['To', 'be', 'or', 'not', 'to', 'be,', 'that', 'is', 'the', 'question']
    assert mysplit("To be or not to be,that is the question") == ['To', 'be', 'or', 'not', 'to', 'be,that', 'is', 'the', 'question']
    assert mysplit("   ") == []
    assert mysplit(" abc ") == ['abc']
    assert mysplit("") == []

def mysplit(strng :str):
    #
    # put your code here
    #
    strng=strng.strip() #.replace(" ","").strip()
    if (strng.isspace() or strng == ""):
        return list()
    return strng.split(" ")

'''

class TestClassDemoInstance:
    value :int = 0

    def test_one(self):
        self.value = 1
        assert self.value == 1
        return self.value

    def test_two(self):
        assert self.value == 0

    def test_three(self):
        self.value = 3
        assert self.value == 3
        return self.value

class TestMainInstance:
    def test_main(self):
        main()
'''

if __name__ == '__main__':
    main()
