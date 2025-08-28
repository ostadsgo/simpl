import simpl 


while True:
    text = input("simpl> ")
    result, error = simpl.run(text)

    if error:
        print(error.as_string())
    else:
        print(result)
