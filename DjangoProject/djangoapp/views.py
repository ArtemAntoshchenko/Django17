from django.shortcuts import render, HttpResponse
from .models import Author, Book
from django.db.models import Count

authors_data=[
    Author(name='Лев Толстой', country='Россия'),
    Author(name='Фёдор Достоевский', country='Россия'),
    Author(name='Эрнест Хемингуэй', country='США'),
]

books_data=[
    Book(title='Война и мир', published_year=1869, is_available=True),
    Book(title='Анна Каренина', published_year=1877, is_available=True),
    Book(title='Преступление и наказание', published_year=1866, is_available=False),
    Book(title='Идиот', published_year=1869, is_available=True),
    Book(title='Старик и море', published_year=1952, is_available=True),
    Book(title='Прощай, оружие!', published_year=1929, is_available=False),
]

def create(request):
    # author_create=Author.objects.bulk_create(authors_data)
    # author_create.book_set.bulk_create(books_data)
    # delete=Author.objects.all().delete()
    # delete_book=Book.objects.all().delete()
    author_create=Author.objects.create(name='Эрнест Хемингуэй', country='США')
    author_create.book_set.create(title='Старик и море', published_year=1952, is_available=True)
    author_create.book_set.create(title='Прощай, оружие!', published_year=1929, is_available=False)
    return HttpResponse()

def filter(request):
    author=Author.objects.all()
    book=Book.objects.all()

    # author_all_books=author.filter(name='Лев Толстой')
    # author_all_books.book_set.filter(id='*')
    # author_all_books=book.filter(author=8)
    # author_all_books_list=author_all_books.values_list()
    # print(author_all_books_list)
    author_all_books=Book.objects.filter(author__name="Лев Толстой")
    author_all_books_list=author_all_books.values_list()
    print(author_all_books_list)

    author_books_count=book.values('author_id').annotate(count=Count('*'))
    print(author_books_count)

    all_books_available=book.filter(is_available=True)
    all_books_available_list=all_books_available.values_list()
    print(all_books_available_list)

    all_books_after1900=book.filter(published_year__gt=1900)
    all_books_after1900_list=all_books_after1900.values_list()
    print(all_books_after1900_list)

    # books_unavailable=book.filter(is_available=False)
    # if books_unavailable:
    #     for i in books_unavailable:
    #         print(i.author_id)

    author_get=Author.objects.get(name='Фёдор Достоевский')
    books_unavailable=author_get.book_set.filter(is_available=False)
    if books_unavailable:
        for i in books_unavailable:
            print(i)

    return HttpResponse()

def connections(request):
    author_create=Author.objects.create(name='Алекса́ндр Пу́шкин', country='Россия')
    book1=Book(title='Евгений Онегин', published_year=1833, is_available=True)
    book2=Book(title='Капитанская дочка', published_year=1836, is_available=False)
    author_create.book_set.add(book1, bulk=False)
    author_create.book_set.add(book2, bulk=False)
    book1_get=Book.objects.get(title="Евгений Онегин")
    author_create.book_set.remove(book1_get)
    author_create.book_set.clear()
    return HttpResponse()