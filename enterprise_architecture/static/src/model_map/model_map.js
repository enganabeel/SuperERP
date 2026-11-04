/** @odoo-module **/
import { Component, onMounted, onPatched, onWillStart, onWillUnmount, useRef, useState } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";

export class EaModelMap extends Component {
    static template = "enterprise_architecture.ModelMap";
    static props = ["*"];

    setup() {
        this.orm = useService("orm");
        this.action = useService("action");
        this.root = useRef("root");
        this.state = useState({ loading: true, data: null, selected: null, view: "map", layer: 0, paths: [], w: 0, h: 0 });
        onWillStart(async () => {
            this.state.data = await this.orm.call("ea.dashboard", "get_model_map", []);
            this.state.loading = false;
        });
        this._redraw = () => this.computePaths();
        onMounted(() => {
            window.addEventListener("resize", this._redraw);
            this.computePaths();
        });
        onPatched(() => {
            if (this._needsPaths) {
                this._needsPaths = false;
                this.computePaths();
            }
        });
        onWillUnmount(() => window.removeEventListener("resize", this._redraw));
    }

    get comps() {
        const m = {};
        for (const c of this.state.data.components) {
            m[c.id] = c;
        }
        return m;
    }

    get visibleRelations() {
        const sel = this.state.selected;
        return this.state.data.relations.filter(
            (r) => !sel || r.source === sel || r.dest === sel
        );
    }

    get selectedInfo() {
        const sel = this.state.selected;
        if (!sel) {
            return null;
        }
        const comps = this.comps;
        return {
            comp: comps[sel],
            outgoing: this.state.data.relations.filter((r) => r.source === sel),
            incoming: this.state.data.relations.filter((r) => r.dest === sel),
        };
    }

    isLinked(id) {
        const sel = this.state.selected;
        if (!sel || sel === id) {
            return true;
        }
        return this.state.data.relations.some(
            (r) => (r.source === sel && r.dest === id) || (r.dest === sel && r.source === id)
        );
    }

    select(id) {
        this.state.selected = this.state.selected === id ? null : id;
        this._needsPaths = true;
    }

    setView(v) {
        this.state.view = v;
        this._needsPaths = v === "map";
    }

    setLayer(id) {
        this.state.layer = id;
        this._needsPaths = true;
    }

    openRecords(comp) {
        this.action.doAction({
            type: "ir.actions.act_window",
            name: comp.name,
            res_model: comp.model,
            views: [[false, "list"], [false, "form"]],
        });
    }

    computePaths() {
        const root = this.root.el && this.root.el.querySelector(".o_ea_map_canvas");
        if (!root || this.state.view !== "map") {
            return;
        }
        const box = root.getBoundingClientRect();
        const pos = {};
        root.querySelectorAll("[data-comp]").forEach((el) => {
            const r = el.getBoundingClientRect();
            pos[el.dataset.comp] = {
                x: r.left - box.left + r.width / 2,
                top: r.top - box.top,
                bottom: r.top - box.top + r.height,
                cy: r.top - box.top + r.height / 2,
                w: r.width,
            };
        });
        const paths = [];
        const counter = {};
        for (const rel of this.visibleRelations) {
            const a = pos[rel.source];
            const b = pos[rel.dest];
            if (!a || !b) {
                continue;
            }
            let d;
            if (Math.abs(a.cy - b.cy) < 5) {
                // same row: arc above the boxes
                const lift = 22 + (Math.abs(a.x - b.x) / 12);
                d = `M${a.x},${a.top} C${a.x},${a.top - lift} ${b.x},${b.top - lift} ${b.x},${b.top}`;
                paths.push({ d, rel, lx: (a.x + b.x) / 2, ly: a.top - lift * 0.75 });
                continue;
            }
            const down = b.cy > a.cy;
            const y1 = down ? a.bottom : a.top;
            const y2 = down ? b.top : b.bottom;
            const k = `${rel.source}`;
            counter[k] = (counter[k] || 0) + 1;
            const my = (y1 + y2) / 2;
            d = `M${a.x},${y1} C${a.x},${my} ${b.x},${my} ${b.x},${y2}`;
            paths.push({ d, rel, lx: (a.x + b.x) / 2, ly: my });
        }
        this.state.paths = paths;
        this.state.w = box.width;
        this.state.h = box.height;
    }

    layerColor(c) {
        return c.color || "#337ab7";
    }
}

registry.category("actions").add("ea_model_map", EaModelMap);
