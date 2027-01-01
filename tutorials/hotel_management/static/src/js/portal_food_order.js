/** @odoo-module */

import { Interaction } from "@web/public/interaction";
import { registry } from "@web/core/registry";
import { rpc } from "@web/core/network/rpc";

console.log("hrellllloooooo")

class PortalFoodOrder extends Interaction {
    static selector = '.portel_food_items'

    setup() {
        this.food_order = []
        this.item_ids = []
        this.food_cart_list = this.el.querySelector('.food_cart_list')
        this.grand_total_text = this.el.querySelector('.grand_total_text')


        console.log("this.food_order ", this.food_order)
        console.log("this.food_order type: ", typeof this.food_order)

        this.line_tot_obj = {}
    }

    dynamicContent = {
        ".add_to_cart": {
            't-on-click' :  (event) => this.AddToCart(event)
        },

        ".confirm_order": {
            't-on-click' : (ev) => this.ConfirmOrder(ev)
        },
    }

    GetGrandTotal = (obj) => {
        console.log("GetGrandTotal working")

        let sum = 0;
        console.log("sum: ", sum)

        for( let el in obj ) {
            console.log('obj : ', obj)
            console.log('el : ', el)
            if( obj.hasOwnProperty( el ) ) {
                sum += parseFloat( obj[el] );
            }
        }
        console.log("sum: ", sum)
        return sum;
    }

    async AddToCart(e) {

        this.item_id = e.currentTarget.getAttribute("data");
        this.image = e.currentTarget.getAttribute("data-img");
        this.name = e.currentTarget.getAttribute("data-name");
        this.price = e.currentTarget.getAttribute("data-price");


        if (this.item_ids.includes(this.item_id)) {

            this.grand_total = 0
            for (let row of this.food_cart_list.children) {
                console.log("if exist: ", row)
                if (this.item_id == row.id) {
                    row.children[2].children[0].value ++
                    this.order_line.quantity = row.children[2].children[0].value

                    this.line_total = this.order_line.quantity * this.price
                    row.children[3].children[0].textContent = `${this.line_total}/-`
                    row.children[3].children[0].value = this.line_total
                    console.log("colll: ", row.children[3].children[0])

                    let objkey = String(row.id)
                    this.line_tot_obj[objkey] = this.line_total;
                    this.grand_total = this.GetGrandTotal(this.line_tot_obj)
                    this.grand_total_text.textContent = `Grand Total: ${this.grand_total}/-`
                }
            }

            console.log("line_tot_obj: ", this.line_tot_obj)
            return
        }

        console.log("line_tot_obj: ", this.line_tot_obj)

        this.item_ids.push(this.item_id)


        this.order_line = {
            'id': this.item_id,
            'image': this.image,
            'name': this.name,
            'price': this.price,
            'quantity': 1,
        }

        console.log("this.order_line: ", this.order_line)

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

            // if (this.order_line.id == this.item_id) {
                console.log(" changeQuantity if working")
                this.order_line.quantity = this.quantity_input.value
                this.grand_total = 0

                console.log("this.food_cart_list.children: ", this.food_cart_list.children)

                    // console.log("input 1 if: ", row.children[2].children[0])

                for (let row of this.food_cart_list.children) {

                    if (this.item_id === row.id) {
                        console.log("input 1: ", row.children[2].children[0])
                        console.log("input id 1: ", row.children[2].children[0].id)

                        console.log("this.item_id: ", this.item_id )
                        // console.log("this.row ", row)
                        console.log("this.row id ", row.id)

                        // let input_filed = row.children[2].children[0].id
                        // console.log('input_filed id', input_filed)
                        // console.log('input_filed id', typeof input_filed)

                        if (this.item_id === row.id) {

                            console.log("input: ", row.children[2].children[0])
                            this.order_line.quantity = row.children[2].children[0].value
                            console.log("this.order_line.quantity: ", this.order_line.quantity)
                            // this.line_total = this.order_line.quantity * this.price
                            // row.children[3].children[0].textContent = `${this.line_total}/-`
                            // row.children[3].children[0].value = this.line_total

                            this.line_total = this.order_line.quantity * this.price
                            row.children[3].children[0].textContent = `${this.line_total}/-`
                            console.log("colll: ", row.children[3].children)
                            console.log("colll: ", this.line_total)

                            let objkey_qty = String(row.id)
                            this.line_tot_obj[objkey_qty] = this.line_total;
                            this.grand_total = this.GetGrandTotal(this.line_tot_obj)
                            this.grand_total_text.textContent = `Grand Total: ${this.grand_total}/-`
                        }
                    }
                }
            // }
        };

        console.log('line.quantity after function: ', this.food_order.quantity)

        if (this.image != 'data:image/png;base64,') {
            this.image_tag = document.createElement("img")
            this.image_tag.setAttribute("t-att-alt", `${this.name} image`)
            this.image_tag.setAttribute("src", this.image)
            this.image_tag.setAttribute("class", 'rounded')
            this.image_tag.setAttribute("width", '80px')
            this.image_tag.setAttribute("height", '80px')
            img_col.appendChild(this.image_tag)
        }

        else {
            this.image_tag = document.createElement("img")
            this.image_tag.setAttribute("t-att-alt", `${this.name} image`)
            this.image_tag.setAttribute("src", '/hotel_management/static/img/Image-not-found.png')
            this.image_tag.setAttribute("class", 'rounded')
            this.image_tag.setAttribute("width", '80px')
            this.image_tag.setAttribute("height", '80px')
            img_col.appendChild(this.image_tag)
        }

        this.text_col = document.createElement("div");
        this.text_col.setAttribute("class", "col-4 text-left")
        this.rows.appendChild(this.text_col)

        this.food_name = document.createElement('h5')
        this.food_name.textContent = this.name
        this.text_col.appendChild(this.food_name)

        this.food_price = document.createElement('p')
        this.food_price.textContent = this.price
        this.text_col.appendChild(this.food_price)

        this.quantity_col = document.createElement('div')
        this.quantity_col.setAttribute("class", "col-2 text-left align-content-center qty_input_div")
        this.rows.appendChild(this.quantity_col)

        this.quantity_input = document.createElement('input')
        this.quantity_input.setAttribute("type", "number")
        this.quantity_input.setAttribute("class", "quantity_input")
        this.quantity_input.setAttribute("style", "width:50px")
        this.quantity_input.setAttribute("id", this.item_id)
        this.quantity_input.addEventListener("change", changeQuantity)
        this.quantity_input.defaultValue = 1
        this.quantity_col.appendChild(this.quantity_input)

        this.line_total_col = document.createElement('div')
        this.line_total_col.setAttribute("class", "col-3 text-end align-content-center qty_input_div")
        this.rows.appendChild(this.line_total_col)

        this.line_total_text = document.createElement('p')
        this.line_total_text.setAttribute("class", "line_total_text")
        this.line_total_text.setAttribute("value", this.order_line.quantity * this.price)
        this.line_total_text.textContent = `${this.order_line.quantity * this.price}/-`
        this.line_total_col.appendChild(this.line_total_text)

        // this.grand_total_row = document.createElement("div");
        // this.grand_total_row.setAttribute("class", "row");
        // this.food_cart_list.appendChild(this.grand_total_row);

        for (let row of this.food_cart_list.children) {
            this.grand_total = 0
            if (this.item_id == row.id) {
                let objkey_1 = String(row.id)
                this.line_tot_obj[objkey_1] = this.price;
                this.grand_total = this.GetGrandTotal(this.line_tot_obj)
                this.grand_total_text.textContent = `Grand Total: ${this.grand_total}/-`
            }
        }

        this.food_order.push(this.order_line)
    }

    async ConfirmOrder(e) {
        if (this.food_order.length <= 0) {
            return
        }

        e.preventDefault()


        this.order_line.quantity = this.quantity_input.value

        let data = await this.waitFor(rpc("/website/foodorder/create", {
            'food_order' : this.food_order,
            }
        ));

        this.grand_total_text.textContent = ""


        this.food_order = []
        this.item_ids = []

        while (this.food_cart_list.hasChildNodes()) {
            this.food_cart_list.removeChild(this.food_cart_list.firstChild);
        }
        return data
    }
}

registry
    .category("public.interactions")
    .add("hotel_management.portel_food_orders", PortalFoodOrder);