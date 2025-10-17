'''
Q1: Write a for loop to print the numbers from 35 to 45,
inclusive (this means it should include both the 35 and 45).
The output should all be written out on the same line.

Expected Output
35 36 37 38 39 40 41 42 43 44 45
'''
#place code here
for x in range(35,46):
    print(x,end=" ")



'''
Q2: Write a loop to print 26 to 40 inclusive
(this means it should include both the 26 and 40).
The output should all be written out on the same line.

Sample Run
26 27 28 29 30 31 32 33 34 35 36 37 38 39 40
'''
#place code here
for x in range(26,41):
    print(x,end=" ")



'''
Q3: Write a loop to print the control variable "i" for
range 1 to 10 inclusive (this means it should include
both the 1 and 10) with a step parameter of 2. The output
should all be written out on separate lines.

'''
#place code here
for x in range(0,11,2):
    print(x)



'''
Q4: Write a for loop to print the numbers 0, 7, 14, 21 … 77
on one line.

Expected Output
0 7 14 21 28 35 42 49 56 63 70 77
'''
#place code here
for x in range(0,78,7):
    print (x,end=" ")



'''
Q5: Write a for loop to print the numbers 76, 70, 64, ...34
on one line.

Expected Output
76 70 64 58 52 46 40 34
'''
#place code here
numlist=[]
for x in range(34,77,6):
    numlist.append(x)
numlist.sort(reverse=True)
for x in numlist:
    print(x,end=" ")


'''
Q6: Write a for loop to print all the even numbers from
350 to 450.

Expected Output
350
352
354
356
358
360
362
364
366
368
...
450

'''
#place code here
for x in range(350,451,2):
    print ("\n"+str(x),end=" ")




'''
Q7: Write code using the range function to add up the series
7, 14, 21, 28, 35, ..... 70 and print the resulting sum.

Expected Output
385
'''
#place code here
sum1=0
for x in range(7,71,7):
    sum1+=x
print(sum1)



'''
Q8: Write code using the range function to add up the series
15, 20, 25, 30, ... 50 and print the resulting sum each step
along the way.

Expected Output
15
35
60
90
125
165
210
260
'''
#place code here
sum1=0
for x in range(15, 51, 5):
    sum1+=x
    print(sum1)




'''
Q9: Write a program that will add up the series of numbers:
105, 104, 103… 3, 2, 1. The program should print the running
total as well as the total at the end. The program should use
one for loop, the range() function, and one print() command.

Sample Run
105
209
312
414
515
615
…
…
…
5555
5559
5562
5564
5565
'''
#place code here
sum2=0
for x in range(105,0,-1):
    sum2+=x
    print(sum2)


'''
Q10: Write a program that asks the user to enter seven ages
and then finds the sum. The input ages should allow for
decimal values.

Sample Run
Enter Age: 25.2
Enter Age: 26.7
Enter Age: 70
Enter Age: 30
Enter Age: 52.6
Enter Age: 24.4
Enter Age: 22
Sum of Ages = 250.9
'''
#place code here
sum4=0
user=[]
agenum=0
for x in range(0,7):
    agenum+=1
    user.append(float(input("Enter an age ")))
print("Sum of ages =",sum(user))


'''
Optional Question: Write a program that will ask a user
how many numbers they would like to check. Then, using a
for loop, prompt the user for a number, and output if that
number is divisible by 3 or not. Continue doing this as many
times as the user indicated. Once the loop ends, output how
many numbers entered were divisible by 3 and how many were
not divisible by 3.

Hint: For a number to be divisible by 3, when the number is
divided by 3, there should be no remainder - so you will want
to use the modulus (%) operator.

Hint: You will need two count variables to keep track of numbers
divisible by 3 and numbers not divisible by 3.

Sample Run 1
How many numbers do you need to check? 5
Enter number: 20
20 is not divisible by 3.
Enter number: 33
33 is divisible by 3.
Enter number: 4
4 is not divisible by 3.
Enter number: 60
60 is divisible by 3.
Enter number: 8
8 is not divisible by 3.
You entered 2 number(s) that are divisible by 3.
You entered 3 number(s) that are not divisible by 3.

Sample Run 2
How many numbers do you need to check? 3
Enter number: 10
10 is not divisible by 3.
Enter number: 3
3 is divisible by 3.
Enter number: 400
400 is not divisible by 3.
You entered 1 number(s) that are divisible by 3.
You entered 2 number(s) that are not divisible by 3.
'''
#place code here





