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
            console.log("room_data: ", this.room_data)
            console.log("room_data type: ", typeof this.room_data)
            console.log("room_data rooms: ", this.room_data.rooms)


            this.el.replaceChildren(renderToElement('hotel_management.rooms_data', {
                rooms : this.room_data.rooms
            }))


            // el.replaceChildren(renderToElement("mail.Message.messageLink", { message }));

        }
    }

    // start() {
    //    this.renderAt(
    //        "hotel_management.rooms_data",
    //        {
    //        rooms: this.room_data,
    //    }, this.el.querySelector(".room_data"));
    // }

}

registry
    .category("public.interactions")
    .add("hotel_management.room_details", RoomDetailsSnippet);



// /** @odoo-module */
//
// import { Interaction } from "@web/public/interaction";
// import { registry } from "@web/core/registry";
//
// class RoomDetailsSnippet extends Interaction {
//     static selector = '.show_room_data';
//
//     setup() {
//         // this.room_data = []
//     }
//
//     async willStart() {
//         console.log("services: ", this.services)
//         this.room_data = await this.services.orm.searchRead(
//             'hotel.management.rooms',
//             [],
//             ['room_no', 'room_image', 'bed_type', 'rate', 'facility_ids'],
//         );
//         console.log("room data: ", this.room_data)
//
//         this.facilities;
//
//         for (let fec of this.room_data) {
//             if (fec.facility_ids) {
//                 console.log(fec.room_no)
//                 console.log(fec.facility_ids)
//             }
//         }
//
//     }
//
//     start() {
//        this.renderAt(
//            "hotel_management.rooms_data",
//            {
//            rooms: this.room_data,
//        }, this.el.querySelector(".room_data"));
//     }
//
// }
//
// registry
//     .category("public.interactions")
//     .add("hotel_management.room_details", RoomDetailsSnippet);