from django.shortcuts import render


def products(request):
    products_list =[
        {
            "id": 1,
            "name" : "laptop",
            "price" : 50000,
            "category" : "Electronics"
        },
        {
            "id": 2,
            "name" : "Mobile",
            "price" : 30000,
            "category" : "Electronics"
        },
        {
            "id": 3,
            "name" : "Keyboard",
            "price" : 2000,
            "category" : "Electronics"
        },
        {
            "id": 4,
            "name" : "Mouse",
            "price" : 1000,
            "category" : "Electronics"
        },
    ]

    return render(request,'SecondApp/products.html',{"products":products_list})
