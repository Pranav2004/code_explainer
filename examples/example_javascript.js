// Example JavaScript Code - Test the Universal Code Explainer

// Variable declarations
const name = "Alice";
let age = 25;
var count = 0;

// Arrow function
const greet = (person) => {
    console.log("Hello " + person);
};

// Traditional function
function add(a, b) {
    return a + b;
}

// For loop
for (let i = 0; i < 5; i++) {
    console.log(i);
}

// For...of loop
const numbers = [1, 2, 3, 4, 5];
for (const num of numbers) {
    console.log(num);
}

// While loop
while (count < 3) {
    console.log(count);
    count++;
}

// If statement
if (age >= 18) {
    console.log("Adult");
} else if (age >= 13) {
    console.log("Teenager");
} else {
    console.log("Child");
}

// Try/catch
try {
    const result = JSON.parse('{"name": "test"}');
} catch (error) {
    console.log("Error parsing JSON");
}

// Class definition
class Dog {
    constructor(name) {
        this.name = name;
    }
    
    bark() {
        console.log("Woof!");
    }
}

// Import statement
import { useState } from 'react';
