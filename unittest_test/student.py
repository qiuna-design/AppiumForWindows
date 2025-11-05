# -*- coding: utf-8 -*-

class Student(object):
    def __init__(self, name, score):
        self.name = name
        self.score = score
    def get_grade(self):
        if self.score < 0:
            print "score is not valid"
            return 'score is not valid'
        if self.score > 100:
            print "score is not valid"
            return 'score is not valid'
        if self.score >= 80:
            return 'A'
        if self.score >= 60:
            return 'B'
        return 'C'