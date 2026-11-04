/** @odoo-module **/
import { Component, onWillStart, useState } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";

export class EaDashboard extends Component {
    static template = "enterprise_architecture.Dashboard";
    static props = ["*"];

    setup() {
        this.orm = useService("orm");
        this.action = useService("action");
        this.state = useState({ loading: true, data: null });
        onWillStart(async () => {
            this.state.data = await this.orm.call("ea.dashboard", "get_data", []);
            this.state.loading = false;
        });
    }

    openModel(kpi) {
        this.action.doAction({
            type: "ir.actions.act_window",
            name: kpi.label,
            res_model: kpi.model,
            views: [[false, "list"], [false, "form"]],
        });
    }
}

registry.category("actions").add("ea_dashboard", EaDashboard);
