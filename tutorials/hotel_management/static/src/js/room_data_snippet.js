/** @odoo-module */

import { Interaction } from "@web/public/interaction";
import { registry } from "@web/core/registry";
import { rpc } from "@web/core/network/rpc";
import { renderToElement } from "@web/core/utils/render";



class RoomDetailsSnippet extends Interaction {
    static selector = '.show_room_data';

    async willStart() {
        this.room_data = await rpc('/room_details', {} )
    }

    start() {
        if (this.room_data) {

            this.el.replaceChildren(renderToElement('hotel_management.rooms_data', {
                rooms : this.room_data.rooms
            }))


            // el.replaceChildren(renderToElement("mail.Message.messageLink", { message }));

        }
    }

}

registry
    .category("public.interactions")
    .add("hotel_management.room_details", RoomDetailsSnippet);
