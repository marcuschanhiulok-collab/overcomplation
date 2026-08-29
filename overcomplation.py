def helloloop7():
    def helloloop6():
        def helloloop5():
            def helloloop4():
                def helloloop3():
                    def helloloop2():
                        def helloloop1():
                            def hello():
                                print("hello,world")
                            hello()
                        helloloop1()
                    helloloop2()
                helloloop3()
            helloloop4()
        helloloop5()
    helloloop6()
helloloop7()
