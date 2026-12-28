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
            }

        }

    AddToCart(e) {
        console.log('action working.: ', e.target.value)
    }
}

registry
    .category("public.interactions")
    .add("hotel_management.portel_food_orders", PortalFoodOrder);