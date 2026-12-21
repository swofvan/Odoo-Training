/** @odoo-module **/

import { Interaction } from "@web/public/interaction";
import { registry } from "@web/core/registry";
// import { rpc } from '@web/core/network/rpc';

console.log("helloooo")

class GalleryCarousel extends Interaction {
    static selector = ".gallery_images_section";

    setup() {
        this.slider = this.el.querySelector('.gallery_images')
        console.log('slider: ', this.slider)
    }

    dynamicContent = {
        // ".check_in_date": {
        //     "t-on-input": (ev) => {
        //         this.check_in = ev.target.value;
        //     },
        // },
    };

}

registry
    .category("public.interactions")
    .add("hotel_management.gallery_carousel", GalleryCarousel);



// const slider = document.querySelector('.carousel-inner');
// console.log("slider: ", slider)
// const slides = slider.querySelectorAll('.carousel-item');
// const slides = slider.querySelector('.carousel-item');

// // Store the total number of images
// const slideCount = slides.length;
// let activeSlide = 0;
//
// print('slideCount: ', slideCount)
//
// // To change the images dynamically every
// // 5 Secs, use SetInterval() method
// setInterval(() => {
//   slides[activeSlide].classList.remove('active');
//   activeSlide++;
//   if (activeSlide === slideCount) {
//     activeSlide = 0;
//   }
//   slides[activeSlide].classList.add('active');
// }, 2000);
