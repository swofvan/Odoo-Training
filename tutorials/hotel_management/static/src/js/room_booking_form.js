/** @odoo-module **/

import { Interaction } from "@web/public/interaction";
import { registry } from "@web/core/registry";
import { rpc } from '@web/core/network/rpc';

class RoomBookingForm extends Interaction {
    static selector = ".booking_form";

    setup() {

        this.data = {}
        this.check_in = ""
        this.expected_days = ""
        this.bed_type = ""
        this.room_facilities = []

        this.booking_validate = false

        this.check_in_error = this.el.querySelector('.check_in_error')
        this.expected_days_error = this.el.querySelector('.expected_days_error')
        this.bed_type_error = this.el.querySelector('.bed_type_error')
        this.room_facilities_error = this.el.querySelector('.room_facilities_error')

        this.check_in_error.classList.add("d-none");
        this.expected_days_error.classList.add("d-none");
        this.bed_type_error.classList.add("d-none");
        this.room_facilities_error.classList.add("d-none");
    }

    dynamicContent = {
        ".check_in_date": {
            "t-on-input": (ev) => {
                this.check_in = ev.target.value;
            },
        },
        ".expected_days": {
            "t-on-input": (ev) => {
                this.expected_days = ev.target.value;
            },
        },
        ".bed_type": {
            "t-on-input": (ev) => {
                this.bed_type = ev.target.value;
            },
        },

        ".room_facilities" : {
            "t-on-input": (ev) => {
                this.room_facilities = ev.target.value;
            }
        },

        ".booking_button": {
            "t-on-click": (event) => this.createBooking(event),
        },
    };

    async createBooking(e) {
        e.preventDefault()

        let data;

        this.check_in_error.classList.add("d-none");
        this.expected_days_error.classList.add("d-none");
        this.bed_type_error.classList.add("d-none");
        this.room_facilities_error.classList.add("d-none");
        this.booking_validate = false

        if (this.check_in == "") {
            this.check_in_error.classList.remove("d-none");
            this.booking_validate = true
        }
        else if (this.expected_days == "" || this.expected_days <= 0) {
            this.expected_days_error.classList.remove("d-none");
            this.booking_validate = true
        }
        else if (this.bed_type == "") {
            this.bed_type_error.classList.remove("d-none");
            this.booking_validate = true
        }
        else {
            this.booking_validate = false
        }

        if (!this.booking_validate) {
            data = await this.waitFor(rpc("/website/accommodation/create", {
                'check_in': this.check_in,
                'expected_days': this.expected_days,
                'bed_type': this.bed_type,
                'room_facilities': this.room_facilities,
                }
            ));
            window.location.href = "/website/booking/success";
        }
        return data
    }
}

registry
    .category("public.interactions")
    .add("hotel_management.room_booking", RoomBookingForm);