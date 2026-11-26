def open_box(num):
    global count
    count = num
    count -= 1
    if count == 0:
        # print("The box is now close")
        return
    open_box(count)
    print("The box is now open., count:", count)


open_box(10)