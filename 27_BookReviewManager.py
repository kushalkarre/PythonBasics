# 27_BookReviewManager.py
# Description: A Book Review Manager system that allows users to manage book reviews with add, count, and display functionalities
# Author: Kushal Karre
# Date: 2026-12-25

'''
Book Review Manager Class
A simple yet effective library book management system that enables users to:
• Create book objects with title and author information
• Add multiple reviews for each book with validation
• Count and display the total number of reviews
• View all reviews in a well-formatted and organized manner
• Useful for maintaining book collections and tracking reader feedback
'''

class Book:

    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.reviews = []

    def addReview(self, review):
        if review:
            self.reviews.append(review)

    def _countReview(self):
        print(f"Total reviews: {len(self.reviews)}")

    def __displayReviews(self):
        print(self.reviews)

book = Book("c++", "Yashwant Kanitkar")

book.addReview('Book is bad')

book._countReview()

book._Book__displayReviews()





