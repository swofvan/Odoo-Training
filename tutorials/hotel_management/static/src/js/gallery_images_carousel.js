/** @odoo-module */

import { Interaction } from "@web/public/interaction";
import { registry } from "@web/core/registry";
import { rpc } from "@web/core/network/rpc";
import { renderToElement } from "@web/core/utils/render";

class GalleryImagesSnippet extends Interaction {
    static selector = '.gallery_alert';

    setup(){
        this.image_no = 0;
        console.log("img no setup: ", this.image_no)
    }

    async willStart() {
        this.gallery_images = await rpc('/gallery_images', {} )
    }

    start() {

        if (this.gallery_images) {
            this.el.replaceChildren(renderToElement('hotel_management.gallery_images', {
                gallery : this.gallery_images
            }))

            const carousel = this.el.querySelector('.gallery_images_carousel')
            const carousel_items = carousel.querySelectorAll('.carousel-item');
            const slideCount = carousel_items.length;

            const show_image = (index) => {
                carousel_items.forEach((img, i) => {
                    img.classList.toggle("active", i === index)
                })
            }

            const prev_image = () => {
                this.image_no = (this.image_no -1 + slideCount ) % slideCount;
                show_image(this.image_no)
            }

            const next_image = () => {
                this.image_no = (this.image_no + 1) % slideCount;
                show_image(this.image_no);
            }

            const prev_btn = document.createElement("a");
            prev_btn.setAttribute("class", "carousel-control-prev");
            prev_btn.addEventListener("click", prev_image);
            carousel.appendChild(prev_btn)

            const prev_icon = document.createElement("i");
            prev_icon.setAttribute("class", "oi fas");
            prev_icon.setAttribute("data-icon", "chevron_left");
            prev_btn.appendChild(prev_icon)

            const next_btn = document.createElement("a");
            next_btn.setAttribute("class", "carousel-control-next");
            next_btn.addEventListener("click", next_image);
            carousel.appendChild(next_btn)

            const next_icon = document.createElement("i");
            next_icon.setAttribute("class", "oi fas");
            next_icon.setAttribute("data-icon", "chevron_right");
            next_btn.appendChild(next_icon)

            setInterval(() => {
                carousel_items[this.image_no].classList.remove('active');
                this.image_no++;
                if (this.image_no === slideCount) {
                    this.image_no = 0;
                }
                carousel_items[this.image_no].classList.add('active');
                }, 5000);
        }
    }
}

registry
    .category("public.interactions")
    .add("hotel_management.gallery_images", GalleryImagesSnippet);