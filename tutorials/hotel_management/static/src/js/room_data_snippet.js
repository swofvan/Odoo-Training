/** @odoo-module */

// import { renderToElement } from "@web/core/utils/render";
// import { publicWidget } from "@web/legacy/js/public/public_widget";
// import { rpc } from "@web/core/network/rpc";
//
// publicWidget.registry.get_product_tab = publicWidget.Widget.extend({
//    selector : '.room_data_section',
//    async willStart() {
//        const result = await rpc('/room_details', {});
//        if(result){
//            this.$target.empty().html(renderToElement('hotel_management.rooms_data', {result: result}))
//        }
//    },
// });

import { Interaction } from "@web/public/interaction";
import { registry } from "@web/core/registry";
// import { rpc } from '@web/core/network/rpc';

class RoomDetailsSnippet extends Interaction {
    static selector = '.show_room_data';

    // setup() {
    //     this.room_data = []
    // }

    async willStart() {
        this.room_data = await this.rooms.orm.searchRead(
            'hotel.management.rooms',
            [],
            ['room_no', 'room_image', 'bed_type', 'rate', 'facility_ids'],
        );
    }

    start() {
       this.renderAt(
           "hotel_management.rooms_data_template",
           {
           rooms: this.room_data,
       }, this.el.querySelector(".room_data"));
    }

}

registry
    .category("public.interactions")
    .add("hotel_management.room_details", RoomDetailsSnippet);