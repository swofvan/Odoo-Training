/** @odoo-module */

import { Interaction } from "@web/public/interaction";
import { registry } from "@web/core/registry";
import { rpc } from "@web/core/network/rpc";
// import { renderToElement } from "@web/core/utils/render";

console.log("hrellllloooooo")

class PortalFoodOrder extends Interaction {
    static selector = '.portel_food_items'

    setup() {
        this.food_order = []
        this.item_ids = []
        this.food_cart_list = this.el.querySelector('.food_cart_list')
    }

    dynamicContent = {
        ".add_to_cart": {
            't-on-click' :  (event) => this.AddToCart(event)
        },

        ".confirm_order": {
            't-on-click' : (ev) => this.ConfirmOrder(ev)
        },

    }

    async AddToCart(e) {
        this.item_id = e.currentTarget.getAttribute("data");
        this.image = e.currentTarget.getAttribute("data-img");
        this.name = e.currentTarget.getAttribute("data-name");
        this.price = e.currentTarget.getAttribute("data-price");

        console.log('item_ids 1st: ', this.item_ids)

        if (this.item_ids.includes(this.item_id)) {
            for (let row of this.food_cart_list.children) {
                if (this.item_id == row.id) {
                    row.children[2].children[0].value ++
                    this.order_line.quantity = row.children[2].children[0].value
                }
            }
            return
        }

        this.item_ids.push(this.item_id)
        console.log('item_ids: ', this.item_ids)

        this.order_line = {
            'id': this.item_id,
            'image': this.image,
            'name': this.name,
            'price': this.price,
            'quantity': 1
        }

        console.log("this.order_line: ", this.order_line)

        // this.food_cart_list = this.el.querySelector('.food_cart_list')

        this.rows = document.createElement("div");
        this.rows.setAttribute("class", "row");
        this.rows.setAttribute("id", this.item_id);
        this.food_cart_list.appendChild(this.rows);

        let img_col = document.createElement("div");
        img_col.setAttribute("class", "col-3 mb-4");
        this.rows.appendChild(img_col)

        const changeQuantity = () => {
            console.log(this.order_line.id)
            console.log(this.item_id)
            if (this.order_line.id == this.item_id) {
                console.log(" changeQuantity if working")
                // this.food_quantity = this.quantity_input.value
                this.order_line.quantity = this.quantity_input.value
                console.log('line.quantity: ', this.order_line.quantity)
            }
        };

        console.log('line.quantity after function: ', this.food_order.quantity)
        
        this.image_tag = document.createElement("img")
        this.image_tag.setAttribute("t-att-alt", `${this.name} image`)
        this.image_tag.setAttribute("src", this.image)
        this.image_tag.setAttribute("class", 'rounded')
        this.image_tag.setAttribute("width", '80px')
        this.image_tag.setAttribute("height", '80px')
        img_col.appendChild(this.image_tag)

        this.text_col = document.createElement("div");
        this.text_col.setAttribute("class", "col-6 text-left")
        this.rows.appendChild(this.text_col)

        this.food_name = document.createElement('h5')
        this.food_name.textContent = this.name
        this.text_col.appendChild(this.food_name)

        this.food_price = document.createElement('p')
        this.food_price.textContent = this.price
        this.text_col.appendChild(this.food_price)

        this.quantity_col = document.createElement('div')
        this.quantity_col.setAttribute("class", "col-3 text-left align-content-center qty_input_div")
        this.rows.appendChild(this.quantity_col)

        this.quantity_input = document.createElement('input')
        this.quantity_input.setAttribute("type", "number")
        this.quantity_input.setAttribute("class", "quantity_input")
        this.quantity_input.setAttribute("style", "width:50px")
        this.quantity_input.addEventListener("change", changeQuantity)
        this.quantity_input.defaultValue = 1

        this.quantity_col.appendChild(this.quantity_input)

        console.log("this.quantity_input: ", this.quantity_input.value)

        this.food_order.push(this.order_line)
    }

    async ConfirmOrder(e) {

        if (this.food_order.length <= 0) {
            let err_row = document.
            return
        }

        e.preventDefault()

        console.log("orderline: ", this.food_order)

        console.log("confirm order is working")

        let data = await this.waitFor(rpc("/website/foodorder/create", {
            'food_order' : this.food_order,
            }
        ));

        this.food_order = []
        this.item_ids = []
        // this.food_cart_list.removeChild(this.rows);
        console.log("orderline empty: ", this.food_order)

        while (this.food_cart_list.hasChildNodes()) {
            this.food_cart_list.removeChild(this.food_cart_list.firstChild);
        }

        return data
    }
}

registry
    .category("public.interactions")
    .add("hotel_management.portel_food_orders", PortalFoodOrder);