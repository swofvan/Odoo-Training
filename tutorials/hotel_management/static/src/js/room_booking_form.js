/** @odoo-module **/

import { Interaction } from "@web/public/interaction";
import { registry } from "@web/core/registry";
import { rpc } from '@web/core/network/rpc';

console.log("hello")

class RoomBookingForm extends Interaction {
    static selector = ".booking_form";


    setup() {

        // this.data = {}
        this.check_in = ""
        this.expected_days = ""
        this.bed_type = ""

        this.room_facilities = ""

        // this.room_no = ""

        // this.check_in_error = false
        // this.expected_days_error = false

        console.log("Counter initialized");
        // console.log("check_in_error: " + this.check_in_error);
        console.log("Counter : " + this.check_in);

    }

    dynamicContent = {
        ".check_in_date": {
            "t-on-input": (ev) => {
                this.check_in = ev.target.value;
                console.log("check-in: ", this.check_in)
            },
        },
        ".expected_days": {
            "t-on-input": (ev) => {
                this.expected_days = ev.target.value;
                console.log("expected_days: ", this.expected_days)
            },
        },
        ".bed_type": {
            "t-on-input": (ev) => {
                this.bed_type = ev.target.value;
                console.log("bed_type: ", this.bed_type)
            },
        },

        // ".room_no": {
        //     "t-on-input": (ev) => {
        //         this.room_no = ev.target.value;
        //         console.log("room_no: ", this.room_no)
        //     },
        // },

        ".room_facilities" : {
            "t-on-input": (ev) => {
                this.room_facilities = ev.target.value;
                console.log('room_facilities: ', this.room_facilities)

                // this.room_filter.push(this.fetch('hotel.management.rooms', ['id', 'room_no'], [['id','=',this.room_facilities]]))
                // console.log('room_filter: ', this.room_filter)
            }
        },

        ".booking_button": {
            "t-on-click": () => this.createBooking(),
        },
    };

    //
    // openModal(msg) {
    //     document.getElementById('#error_modal').show().find('#error').text(msg)
    // }

    async createBooking() {

        let data;

        // localStorage.setItem("data", JSON.stringify(this.data));

        if (this.check_in != "" && this.expected_days != "" && this.bed_type != "" && this.room_facilities != "") {

            if (this.expected_days <= 0) {
                // alert('Expected days must be greater than or equal to 1')
                // openModal("Expected days must be greater than or equal to 1")
                console.log("errorrr")

            }

            else {
                data = await this.waitFor(rpc("/website/accommodation/create", {
                        'check_in': this.check_in,
                        'expected_days': this.expected_days,
                        'bed_type': this.bed_type,
                        'room_facilities': Number(this.room_facilities),
                        // 'room_no': Number(this.room_no),
                    }
                ));
                // alert("Booking Created")
                window.location.href = "/website/booking/success";
            }
        }
        else {
            // alert("Fill Every field")
            // openModal("Please Complete the form")
                console.log("errorrr")

        }

        console.log("final data: ", data)
        return data
    }
}

registry
    .category("public.interactions")
    .add("hotel_management.room_booking", RoomBookingForm);
