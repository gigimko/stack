from main import Stack

mystack = Stack(999)
myopenlist = ["(", "[", "{"]
mycloselist = [")", "]", "}"]

sampleBracket = "333[r4r] 498() {}"


def matches(expression):
    for ch in expression:
        if ch in myopenlist:
            mystack.push(ch)

        elif ch in mycloselist:
            if len(mystack.stack) == 0:
                return False

            top_item = mycloselist.index(ch)
            print(len(mystack.stack))
            if len(mystack.stack) != 0:
                if myopenlist[top_item] == mystack.stack[len(mystack.stack) - 1]:
                    mystack.pop()
            
    if len(mystack.stack) != 0:
        return False
    else:
        return True


if matches(sampleBracket):
    print("matched")
else:
    print("not matched")