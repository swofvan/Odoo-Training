/** @odoo-module */

import { Interaction } from "@web/public/interaction";
import { registry } from "@web/core/registry";
import { rpc } from "@web/core/network/rpc";
import { renderToElement } from "@web/core/utils/render";

class GalleryImagesSnippet extends Interaction {
    static selector = '.gallery_alert';

    setup(){
        this.image_no = 0;

        this.buttons = `
        <a class="carousel_control_prev" data-slide="prev">
            <i class="oi fas" data-icon="chevron_left"/>
        </a>

        <a class="carousel_control_next" data-slide="next">
            <i class="oi fas" data-icon="chevron_right"/>
        </a>
        `
    }

    dynamicContent = {
         ".carousel-control-prev": {
             "t-on-click": (e) => this.prev_image(e)
         },
         ".carousel-control-next": {
             "t-on-click": (e) => this.next_image(e)
         }
    }

    async willStart() {
        this.gallery_images = await rpc('/gallery_images', {} )
    }

    start() {
        if (this.gallery_images) {

            this.el.replaceChildren(renderToElement('hotel_management.gallery_images', {
                gallery : this.gallery_images
            }))
            
            // ---------------------------------------------------------------

            const carousel = this.el.querySelector('.gallery_images_carousel')
            console.log(carousel)

            carousel.appendChild(this.buttons)

            const carousel_items = carousel.querySelectorAll('.carousel-item');
            console.log("carousel_items: ", carousel_items)

            const slideCount = carousel_items.length;
            console.log("length: ", slideCount)
            // this.image_no = 0;

            setInterval(() => {
                carousel_items[this.image_no].classList.remove('active');
                this.image_no++;
                if (this.image_no === slideCount) {
                    this.image_no = 0;
                }
                carousel_items[this.image_no].classList.add('active');
                }, 2000);


            // -------------------------------------------------
        }
    }

    prev_image(ev) {
        ev.preventDefault()
        console.log("prev_image e", e)
        console.log("prev_image this.image_no", this.image_no)

        this.image_no--
        console.log("prev_image this.image_no after", this.image_no)

    }
    next_image(ev) {
        ev.preventDefault()
        console.log("next_image e", e)
        console.log("next_image this.image_no", this.image_no)

        this.image_no++
        console.log("next_image this.image_no after", this.image_no)

    }
}

registry
    .category("public.interactions")
    .add("hotel_management.gallery_images", GalleryImagesSnippet);