/** @odoo-module */

import { Interaction } from "@web/public/interaction";
import { registry } from "@web/core/registry";
import { rpc } from "@web/core/network/rpc";
// import { renderToElement } from "@web/core/utils/render";

console.log("hrellllloooooo")

class PortalFoodOrder extends Interaction {
    static selector = '.portel_food_items'

    setup() {
        this.order_line = []
        console.log("setup:  ", this.order_line)
    }

    dynamicContent = {
        ".add_to_cart": {
            't-on-click' :  (event) => this.AddToCart(event)
        },

        ".confirm_order": {
            't-on-click' : (ev) => this.ConfirmOrder(ev)
        }

        }

    async AddToCart(e) {
        let item_id = e.currentTarget.getAttribute("data");
        let image = e.currentTarget.getAttribute("data-img");
        let name = e.currentTarget.getAttribute("data-name");
        let price = e.currentTarget.getAttribute("data-price");

        console.log('image: ', image)

        this.food_cart_list = this.el.querySelector('.food_cart_list')

        let rows = document.createElement("div");
        rows.setAttribute("class", "row");
        this.food_cart_list.appendChild(rows);

        let img_col = document.createElement("div");
        img_col.setAttribute("class", "col-3");
        rows.appendChild(img_col)

        this.food_quantity = 1

        this.order_line.push({
            'id' : item_id,
            'image' : image,
            'name' : name,
            'price' : price,
            'quantity': this.food_quantity
        })

        const changeQuantity = () => {
            for (let line of this.order_line) {
                console.log('line: ', item_id)
                if (line.id == item_id ) {
                    console.log("if working")
                    this.food_quantity = this.quantity_input.value
                    console.log('line.quantity: ', this.food_quantity)
                }
            }

        };

        this.image_tag = document.createElement("img")
        this.image_tag.setAttribute("t-att-alt", `${name} image`)
        // this.image_tag.setAttribute("t-att-src", `image_data_uri(${image})`)
        this.image_tag.setAttribute("src", "data:image/jpg;base64," + image);
        // this.image_tag.src = `data:image/jpg;base64,${image}`
        img_col.appendChild(this.image_tag)

        this.text_col = document.createElement("div");
        this.text_col.setAttribute("class", "col-6 text-left")
        rows.appendChild(this.text_col)

        this.food_name = document.createElement('h5')
        this.food_name.textContent = name
        this.text_col.appendChild(this.food_name)

        this.food_price = document.createElement('p')
        this.food_price.textContent = price
        this.text_col.appendChild(this.food_price)

        this.quantity_col = document.createElement('div')
        this.quantity_col.setAttribute("class", "col-3 text-left")
        rows.appendChild(this.quantity_col)

        this.quantity_input = document.createElement('input')
        this.quantity_input.setAttribute("type", "number")
        this.quantity_input.setAttribute("style", "width:50px")
        this.quantity_input.addEventListener("input", changeQuantity)
        this.quantity_input.defaultValue = "1"
        this.quantity_col.appendChild(this.quantity_input)

        console.log("this.quantity_input: ", this.quantity_input.value)

        // this.order_line.push({
        //     'id' : item_id,
        //     'image' : image,
        //     'name' : name,
        //     'price' : price,
        //     'quantity': this.food_quantity
        // })
    }

    async ConfirmOrder(e) {
        e.preventDefault()

        console.log("confirm order is working")
        console.log("orderline: ", this.order_line)

        let data = await this.waitFor(rpc("/website/foodorder/create", {
            'food_order' : this.order_line,
            }
            ));

        return data
    }
}

registry
    .category("public.interactions")
    .add("hotel_management.portel_food_orders", PortalFoodOrder);


// def image_data_uri(source: Buffer) -> str:
//     """This returns data URL scheme according RFC 2397
//     (https://tools.ietf.org/html/rfc2397) for all kind of supported images
//     (PNG, GIF, JPG and SVG), defaulting on PNG type if not mimetype detected.
//     """
//     base64_source = base64.b64encode(source)
//     return 'data:image/%s;base64,%s' % (
//         FILETYPE_BASE64_MAGICWORD.get(base64_source[:1], 'png'),
//         base64_source.decode(),
//     )