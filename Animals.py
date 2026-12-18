#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Dec 18 11:06:26 2026

@author: dduser
"""

class Animal:
    def __init__(self, name):
        self.name = name
    
    def speak(self):
        print(f"{self.name} makes a sound!")

class Cat(Animal):
    def speak(self):
        return f"{self.name} makes a Meows!"

class Dog(Animal):
    def speak(self):
        return f"{self.name} makes a Barks!"

dog = Dog("Boss")
cat = Cat("Murzik")

print(dog.speak())
print(cat.speak())

def animal_sound(animal):
    print(animal.speak())