from flask import Flask, render_template, request, redirect, url_for
from menuitems import menu as menu_items

# this will hold all of the orders from the user
cart = []

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')

@app.route('/menu')
def menu():
    return render_template('menu.html', items=menu_items)

@app.route('/order', methods=["GET", "POST"])
def order():
    # do we need to show the form or process the form?
    if request.method == "GET":
        # the user clicked the link, so lets show the form
        return render_template('orderform.html', items=menu_items)
    else: # the user filled out the form
        index = int(request.form.get('item-name'))
        pizza_dict = menu_items[index]
        pizza_name = pizza_dict.get('item')
        pizza_price = pizza_dict.get('price')
        instructions = request.form.get('instructions')
        quantity = int(request.form.get('quantity'))
        cost = quantity * pizza_price
        # lets put the pizza in the cart
        pizza_order = {
            "order_number": len(cart) + 1,
            "pizza_index": index,
            "quantity": quantity,
            "instructions": instructions,
            "cost":cost
        }
        cart.append(pizza_order)
        return render_template("confirmation.html",
                                pizza_name=pizza_name,
                                quantity=quantity,
                                price_of_pizza=f'{pizza_price:.2f}',
                                cost=f'{cost:.2f}',
                                instructions=instructions
                                )



@app.route('/cart')
def show_cart():
    if len(cart) == 0: # the cart is empty
        return render_template('orderform.html', items=menu_items)
    else:
        # create a template file that will show the items in your cart
        # loop through the cart list and show the item name, quantity, and cost for each item formatted to 2 decimal places
        # example: Classic Caesar Salad 4 $36.00
        # also at the bottom of the page list the total cost of the cart
        total_cost = 0
        for item in cart:
            total_cost += item.get('cost')

        return render_template('cart.html',
                               cart_items=cart,
                               menu_items=menu_items,
                               total_cost=f'{total_cost:.2f}'
                               )

@app.route('/edit/<int:cart_index>', methods=["GET", "POST"])
def edit(cart_index):
    if cart_index >= len(cart):
        return redirect('/cart')
    else:
        if request.method == "POST":
            # in a real app we would need to update our cart with the new
            # cart_item dictionary
            return "<h1>order updated!</h1>"
        #show a form for my user to edit the data in for this item
        cart_item = cart[cart_index]

        return render_template('editform.html', cart_item=cart_item,
                               items=menu_items, cart_index=cart_index)



@app.errorhandler(404)
def page_not_found(error):
    return render_template('404.html'), 404

