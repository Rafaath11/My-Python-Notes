# PROGRAMMING 101

<aside>

<img src="../assets/download (93).jpg" alt="Shouko Komi" width="300">

🍜
ALL PROGRAMMING IN A SINGLE FILE FROM SCRATCH ✈️ My personal notes!

</aside>

# Intro to Programming:

## What is programming? - [major key points] 💻

programming is the process of preparing instructional program for a device.

Attempting to get a computer to complete a specific task without making mistakes.

- Imagine programming is like teaching my less intelligent friend to build a Lego set except he has lost the instructions manual, so he can only build based on my commands!
- Remember my friend is far from competent on his own and so i must give him Exact instructions on how to build.
  - If there is even one piece wrong the entire Lego set will be ruined.
- Replace that friend with a computer that’s how programming is done and code is the language used to communicate.
- Computers are very dumb we have build and trained to very smart. By programming data to respond to set of instructions. Actual functionality of a computer is how we manipulated to serve our needs!

Computer only understands Machine code.

- A series of 1’s and 0’s fed and interpreted by the computer.
  - Only way a computer can read English instructions.

Imagine if i speak telugu and my friend speaks Chinese which i have no idea to how to speak his language and vice versa. To solve this problem we both communicate in a single language called English. The same way when we need to give instructions to a computer we need to speak in a binary language that machine understands. But we can translate every instruction in binary and if we try it would take hours or almost impossible to decode the instructions into binary for the computer to understand. This is where programming languages are important as they act as a medium between human understanding and computer understanding.

- Programming languages serves as a middle-man of sorts.
- Translate your instructions into machine code. A win win situation!
  - The series of 0’s and 1’s that computer can understand.

> Programming languages serves as interpreters for converting languages into other languages - Faster than converting by hand. Backbone of every program!

Each language has its own unique uses and how they operate - java and python for general purpose. HTML/CSS - Designed for specific tasks - web page design

Each language also varies in how powerful it is - JavaScript isn't used for big problems, Python and java are!

Each language has an attribute known as power or level - basically how similar it is to machine learning code.

Low-level Programming languages - Assembly or C.

High-level Programming languages - Java or Python.

The Lower the level → More similar to machine code.

Each language has other minor differences - Explore to find one which you like since there are thousands of em.

### IDE: INTEGRATED DEVELOPMENT ENVIRONMENT

IDE are used to write, run and debug code and also convert it to machine code.

IDE’s are like any other program on my computer except used for facilitation of code - IDE provides graphic interface on the computer for the programmer to write code seamlessly.

ex: NetBeans, IntelliJ , Visual studios etc.

without facing problems with complication or interpretation of the program.

- In addition to a place to write code, IDE’s also Include - Built in Error-Checking for when code does not go correct.
  - Auto fill for frequent used words.
  - project Hierarchy
  - A big step from previously used methods of programming - Additionally has windows, such as one for console, installing packages, extensions, project hierarchy, preview screens etc.
- Each programing language has its own sets of rules it has to follow within a IDE called syntax. - I cannot type rubbish into the IDE and expect the computer to understand it. We need syntax.

Learning a computer language is similar to that of learning a real-life language. - All programming languages must follow a set of syntax or rules just like in the real world language such as grammar.

### SYNTAX: Rules to be followed to a tee if i want my program to run correctly.

```python
print('HELLO WORLD')
if 10 > 5:
    print("This is true!")
    print("I am tab indentation")
else:
	print("I have no indentation")
```

- How to type out certain functions.
- What you put at the end of each line of code.
- How you set up certain functions.

Syntax for each programming language is unique!

Braking programming rules lead to Error

Specifying Variable in different languages - Example lets initialize a variable in Java, Python and JavaScript - [Variables are basically they hold information.] →

java ⇒

```java
int variable = 3;
```

```java
public class Main
{
	public static void main(String[] args) {
	    int x = 10;
		System.out.println("Hello World "+ x );
	}
}
```

Python ⇒

```python
variable = 10
print(variable)
```

JavaScript ⇒

```jsx
var x = 3;
```

Remember computers are pretty dumb if i have forgotten one semicolon or misplaced a character, the entire program will not run and send me back a syntax error .

Think of it like you have forgotten a comma in a sentence or a full stop that can change the actual meaning of the sentence! - If you forget one semicolon or misplace a character, the entire program will not run and send you back a syntax error message.

<aside>
📎

Ex1: LET’S EAT, GRANDMA🥰. and

Ex2: LET’S EAT GRANDMA😈.

The entire context of the sentence changes when dealing with syntax errors!

</aside>

---

### CONSOLE:

Now that we know how to write code, and where to write code, how do we know that our program worked?

Programmers keep track of their progress by looking at the console - A text interface within the computer that us programmers can use for a variety of purposes.

- The main use of console is to output text from the program using code.
- More specifically a print statement. - Prints text to the console for the programmers viewing pleasure.

To use a print statement, simply instruct the console to print, and then include whatever you want to be printed inside the parenthesis. - Using python, we can print to the console like so.

```python
print("hello world")
print(7+5)
```

The print statement will vary depending on the language - Ex: In java, there are actually multiple versions of the print statement depending on whether or not you want a line break

```java
System.out.print("Hi");
System.out.print("Hi");
System.out.println("New line");

# Console:
HiHi
New line
```

The console is mainly a Developer Tool - Not usually meant to be used and interacted with by the end user except in very abstract cases .

- Text-based games/ simple programs

Tends to be hidden away behind the scenes. Don’t try and implement the console in the final product.

---

### Computers are Dumb:

The computer already knows how to do Simple arithmetic. - Addition, Subtraction, Multiplication, Division

- You’ll be able to print the result of the math operations in an IDE. May seem useless, but comes in handy extremely often.

Building a Calculator APP:

- We’d need to utilize this functionality in order to correctly display the answer to an arithmetic problem. When user tries to add, sub, mul, div numbers.

Most programming languages has an additional operator known as modulus. - Represented with % . - Allows us to get the remainder of a divisional operator.

- When we take 10 mod 3 ⇒ We essentially tell the computer to divide 10 by 3, ignore the answer, and give us the remainder → 1 .

```python
print(10 % 2) => 1
print(50 % 2) => 0
```

This is extremely useful when determining if a number is even or odd.

- If a number modulo 2 is 0 → The number is even .
- If a number modulo 2 is 1 → The number is odd .

---

### Strings:

Strings are another way of saying text. - ‘Hello world’ “A” “b” “Ni-hao”

- Anything enclosed by quotation marks is denoted as a string.

Combining Knowledge - String Concatenation :

```python
print ("game over 4 was your final score")
# This is one method anything inside the "" - becomes a string!
print ("Game over "+ 4 +" was your final score.")
# This uses concatenation to combine strings\
print("Game over, "+ (4+4) +" was your final score.")
# Console => Game over, 8 was your final score.
```

Put space before and after the strings during concatenations.

- 4 in quotation marks is treated as STRING.
- 4 without quotation marks is treated as INTERGER.

---

## What are Variable’s? [imp] 📦

variables are something that can store information. - can be referenced and manipulated.

![image.png](image.png)

Variables are like a carboard boxes which are used to store items in them when can be changed and replaced or modified.

- Each variable has a type, a name, and a piece of information stored inside of it. - Name is simply a name for the variable.
  ![image.png](image%201.png)

---

### Types of variable:

There are many types of variables, But we will be focusing on Primitive type variables - Integers, Booleans, Floats, Doubles, Strings, and Chars.

![image.png](image%202.png)

### Integers: Int

A Variable that can store whole values :: -2, 147, 484, 654, to 2, 147, 483, 648…

CAN’T and WILL NOT hold any decimal values.

### Boolean: bool

- Boolean can store a value either true or false.
- Can only hold true and false - No other type of information.
- Extremely useful for conditional statements .
  ![image.png](image%203.png)

### Floats and Doubles:

Both are type of floating point data types - Can store numbers with decimal places.

**FLOAT VARIABLES:**

- Can store up to 32 bits of information.

**DOUBLE VARIABLES:**

- Can store up to 64 bits of information.

### Strings: str

What we talked about before, except stored somewhere in a variable. - Useful for displaying text and storing input information.

Useful for displaying text and storing input information. - Information the user puts into our program.

Also useful for outputting information in a readable format for the user.

### Char: Character

Char → character, Each hold one character. Useful when a programmer wants to read one button press of a character in a string without using a string variable.

- Ex: Game Controlled by keyboard.

> TIP: You can store char’s in a String variable, but not Strings longer than 1 character in a char variable. ex: ‘.’ “#” “r” “ \* ” …

---

Variables are useful in programming language as we are able to store data, Often times you’re going to want to keep track of things such as a user’s name or score

- By creating a variable you can store this information in that variable and then reference, add to or modify it.
  ![image.png](image%204.png)
- Other important uses for variables - Taking input from user.
- Making your program have variability - Have it change based on certain factors .
- Manipulating variables is necessary for many tasks in programming.

---

### Manipulating Variables:

When creating a variable the memory creates a little space that stores my variable name and its contents.

```python
int x = 10;
```

![image.png](image%205.png)

![image.png](image%206.png)

![image.png](image%207.png)

![image.png](image%208.png)

We can even make a variable without contents inside of it. We can later fill in the data or leave it.

**Reason to do so**:

- Because you want to store information in the variable down the road.
- Because you are going to use it to store information given to you by the user.
- Trying to reference a blank variable will result in a NullPointerException - generally want to avoid this.

### What if we create a new variable and link to the existing variable? [Dual pointer]

![image.png](image%209.png)

- The channelName is being redirected to the name variable which stores NullPointerException That means it is not pointing to anything (empty)
- Now we have two variables which can be used to make a call or reference.

### Changing Variables[Updating content]

Its just like taking the cardboard box out of the storage container removing the content and replacing the content and placing the cardboard box back in the shelf.

```python
age = 10
print(age)

age = 20
print(age)
```

When we run the first 2 lines it shows 10 as the output but when we update it to 20 and then run the code it updates itself to 20.

Ex: Imagine making a RPG game:

We want to make an RPG Game which has different stats:

![image.png](image%2010.png)

![image.png](image%2011.png)

By continuously updating the stats we can level up our character.

After code is run its course, Variables are deleted in memory and it makes space for repetition or changes.

### Other ways of Manipulating Variables:

Integer, Float, and double variables can be - Added, Subtracted, Multiplied, Divided, Modulus

- String variables can be added
- Char’s and Boolean’s can’t be operated on

![image.png](image%2012.png)

![image.png](image%2013.png)

![image.png](image%2014.png)

camelCase - First letter in the word is not capital but the continuing word should be in capitals → playerScore = 20;

when we dive deep into programming we need to name variables such as playerScoreBeforeTheFinalBoss → This makes it easy to read.

playerscoreafetertheboss → This is difficult to read.

- We can also use underscore → player_score

## Conditional Statements: ⁉️

The statements that change the path of our code depending upon the condition. - Depending upon certain conditions, we want our code to do different things.

Main type of conditional statement - IF statement

- The most basic conditional statement is the If statement - If something is True do this, otherwise do something else.

![image.png](image%2015.png)

![image.png](image%2016.png)

```python
if (Thing is True) {
	Do what’s inside the curly braces
}
```

Most programming languages uses braces( )

- IF the statement is true, whatever enclosed inside a set of curly braces directly after the if statement will run.

```python
if (Thing isn't True) {
	Skip what's inside the curly braces
}
```

![image.png](image%2017.png)

Each of these statements are evaluated as Booleans - True or False.

if the condition is true the program evaluates the inside code or else it just forgets the inside code existed.

Else-if statement will only be evaluated if the preceding if (or if-else) statement was bypassed due to it being false.

- If the statement is true run the code:
  ![image.png](image%2018.png)
- Elif another statement is true then run the other code or the same code:
  ![image.png](image%2019.png)
- Else print the last option in the code:
  ![image.png](image%2020.png)

Example for if- Else statements:

![image.png](image%2021.png)

The if condition is true:

![image.png](image%2022.png)

Else condition is true:

![image.png](image%2023.png)

check the initial statement - 1. If it’s true we run that segment of code and move on with the program. - 2. If its not true we move on to any else if statement and evaluate those conditional statements. - 3. If any of them are not true then lastly run the segment of code from the else and move on.

![image.png](image%2024.png)

Good practice to use a else statement to exit the program.

Switch Statements: The Switch statement is an easily collapsible way to write many if-else statements - You input a variable, then determine which “cases” that variable could be:

![image.png](image%2025.png)

![image.png](image%2026.png)

Always need to code a default case. - that do not fit the above requirement.

### The usefulness of Conditional Statements -

Adds variability to program - Program runs differently based on user input.

If a user does something, We want to be able to adapt accordingly - without, a program would run the same way every time. Depending upon the user’s input.

Ex: We can create a dialog box in the beginning of a website to check whether a User is above or below 18 years to use the webpage respectfully using conditional statements.

## Arrays [🤵🏻‍♀️🤵🏻‍♂️🤵🏻👰🏻👰🏻‍♂️👰🏻‍♀️]

Variables are very good at storing singular bits of information . - As a result, they are unable to hold more than one piece of data.

![image.png](image%2027.png)

If we want to create a grocery list in a variable we would have a lot of trouble doing simple task such as searching for milk. Deleting chocolates etc.

This problem is solved using a Array.

An Array is a list of something - it can consist anything.

- can be a integer
- can be a string
- can even be a other array’s

All information in an array is related. - like columns in Google sheets or Excel documents.

Programmers use arrays when there is a lot of variables that needs data to be stored. - easily surfable.

![image.png](image%2028.png)

Example: Startup Company

Start - UP company with 10,000 Users

- Ever time a person wants to create a new username, we want to check to see if the account name has already been taken.
- An array can be useful to check within 10,000 users to check whether the user name is taken.

![image.png](image%2029.png)

### Referencing Arrays:

The single most important thing to note about arrays is how we reference each element inside of them .

![image.png](image%2030.png)

![image.png](image%2031.png)

To reference any value in the array we handle their index and index starts from 0 in any programming language .

![image.png](image%2032.png)

This happens because when we initialize a array we are creating a space in the memory which can allocate the data now, or save it for later. - it also creates a size of exactly what u give it no more or no less. Great when you want to access elements in a array because computer knows the exact location in the memory where it is stored.

Downside is we cannot extend the size. Once the array is set it cannot be extended.

![image.png](image%2033.png)

![image.png](image%2034.png)

![image.png](image%2035.png)

We cannot add a new name to the array. - This responds with a error message.

When initializing an array, You must determine its type then and there - Example: String array, Integer Array, Double Array, etc.

They have to all be the same type.

### 2D Arrays -

Putting an array inside an array is known as a 2- Dimensional Array - Similar to Matrices in math/ physics classes.

![image.png](image%2036.png)

We can reference the 2-Dimensional array by specifying the position index

A 3- Dimensional Array consist of a Array inside a Array inside a Array.

---

## Loops 🔁

![image.png](image%2037.png)

A Programming loop is used to run certain instructions repeatedly - Very useful for repeated sections of code. 🔁

3 Different types of loops:

1. For loop - Consists of 3 parts
   1. Used when you would like to carry out a certain set of instructions numerous times.
   2. A conditional statement that integer must reach to exit the loop.
   3. An operation to modify the integer value after the instructions inside of the loop are completed.
   4. 3 parts - Mostly the loop contains a int value (int i = 0;) the condition value it needs to satisfy to exit the loop (i< 100) and a operation to modify the int value after the instructions inside of the loop are completed (i ++) .

   ![image.png](image%2038.png)

Example - We make a for loop by giving it instructions:

```java
for (int = 0; i < 3; i++) {
	System.out.println("Hello World");
}
// console: Hello World
//          Hello World
//          Hello World
//          Hello World
```

In the above program we gave a value , we specified a condition, and lastly we wanted it to loop until the requirement is met and also by modifying the value using i++.

The program terminates when the requirement is satisfied.

> When using a for loop, you MUST make sure you set up a condition that, given the initial integer value and the operation, will at some point be met - otherwise a infinity loop will occur.

```java
for (int i = 10; i > 0; i++){
	System.out.println("Hello")
}
// Output : This loops infinitly
```

1. The For Each Loop
   1. Used for iterating through entire arrays and lists
   2. The loop will go through each element in the array and carry out a set of instructions for each value.
   3. Useful for performing operations across an entire collection of data.

   seq = [18, 20, 32]

   for each x of seq

   print x

   end

   ![image.png](image%2039.png)

2. **While loop**:
   1. The while loop continually carries out its instructions while a conditional statement given to it is true.
   2. Similarly to a for loop, but broken apart.
   3. Can sometimes be used to purposely create an infinite loop.

   While loops does not crash the computer and most programs are written to loop infinitely to continues iterating - Example: In most games while loop is run to completely iterate the code and run repeatedly to refresh the code and make it playable.

   ```java
   while (True) {
   	playgame();
   }
   ```

Extension of a while loop: Do -While loop :

- A Do-While loop is very similar to while loops - However, will always carry out instructions AT LEAST ONCE.
- Instructions inside loop will run once before checking the conditional statement.

![image.png](image%2040.png)

**Benefits of loops** :

- Performs operations many times in a row
- Able to iterate through arrays and lists
- Decrease Clutter of your code.

![image.png](image%2041.png)

## Errors ⛔

Code doesn’t always work as expected

- These are known as errors - come up often in Computer Science.

There are three different types -

- Syntax Errors
- Runtime Errors
- Logic Errors

1. SYNTAX ERRORS:
   1. Parts in your program where you fail to meet the programming rules, resulting in an error.
   2. Usually the easiest of the 3 to solve
   3. <u>Highlighted by the IDE in most cases</u>

   Most IDE will highlight and does not let the user run the program if he/she has a syntax error.

   The IDE provides error information in the console for the user to understand what he might have done.

![image.png](image%2042.png)

![image.png](image%2043.png)

1. RUNTIME ERROR:
   1. Don’t appear until you actually ‘run’ the code.
   2. Caused by a part of your code not being able to be computed in a reasonable amount of time - Most common form → The Infinite Loop .

   Example:
   1. Sit down with your friend
   2. put the office on repeat
   3. Tell your friend can leave when Michael makes a “That’s what she said ” joke

   Instead of putting the office i have played friends - That means no Michael and joke.

   That means my friend would be sitting with me and cannot leave. - This is what happens in the computer.
   - It is given some condition with no feasible way to finish that task.
   - Puts the computer in error mode .
   - Will never reach the ending condition, causing a crash.

   ```java
   for (int i = 100; i > 99; i++) {
   	System.out.println("Hello")
   }
   ```

   ![image.png](image%2044.png)

2. LOGIC ERROR:
   1. The code runs smoothly without runtime or syntax errors, but the result isn’t what you wanted.
   2. Often the hardest type of errors to solve - Most of the time, the error is unknown to the programmer.

   ![image.png](image%2045.png)

   One strategy is coding incrementally - Test your application often so that if you mess up you know where the error is.

   ![image.png](image%2046.png)
