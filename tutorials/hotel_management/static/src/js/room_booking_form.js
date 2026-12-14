/** @odoo-module **/

import { Interaction } from "@web/public/interaction";
import { registry } from "@web/core/registry";
import { rpc } from '@web/core/network/rpc';

console.log("hello")

class RoomBookingForm extends Interaction {
    static selector = ".booking_form";

    setup() {

        this.data = {}
        this.check_in = ""
        this.expected_days = ""
        this.bed_type = "single"

        this.check_in_error = false
        this.expected_days_error = false

        console.log("Counter initialized");
        console.log("check_in_error: " + this.check_in_error);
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

        ".booking_button": {
            "t-on-click": () => this.createBooking(),
        },
    };

    async createBooking() {

        console.log(this)
        console.log("new check-in: " + this.check_in)
        console.log("booking is working")

        localStorage.setItem("data", JSON.stringify(this.data));

        const data = await this.waitFor(rpc("/website/accommodation/create", {
                'check_in': this.check_in,
                'expected_days': this.expected_days,
                'bed_type': this.bed_type,
            }
        ));

        console.log("final data: ", data)
        alert("Booking Created")
        return data
    }
}

registry
    .category("public.interactions")
    .add("hotel_management.room_booking", RoomBookingForm);
