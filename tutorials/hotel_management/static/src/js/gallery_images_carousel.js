/** @odoo-module */

import { Interaction } from "@web/public/interaction";
import { registry } from "@web/core/registry";
import { rpc } from "@web/core/network/rpc";
import { renderToElement } from "@web/core/utils/render";

class GalleryImagesSnippet extends Interaction {
    // static selector = '.gallery_images_section';
    static selector = '.gallery_alert';

    async willStart() {
        this.gallery_images = await rpc('/gallery_images', {} )
        // console.log("hello: ",this.gallery_images )
    }

    start() {
        if (this.gallery_images) {
            // console.log("gallery: ", this.gallery_images)
            // console.log("gallery type: ", this.gallery_images.gallery)

            this.el.replaceChildren(renderToElement('hotel_management.gallery_images', {
                gallery : this.gallery_images
            }))
        }

        // for (let i of this.gallery_images.gallery) {
        //     console.log("looop i", i.image.content)
        // }
    }

    // dynamicContent = {
    //     // ".carousel-inner": {
    //     //     "t-on-input": (ev) => {
    //     //         this.check_in = ev.target.value;
    //     //     },
    //     // },
    //
    // }
}

registry
    .category("public.interactions")
    .add("hotel_management.gallery_images", GalleryImagesSnippet);

