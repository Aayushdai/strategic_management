/** @odoo-module **/

// Sales (quotations and sales orders from the Sales app).
// These functions become methods of StrategicNavigationShell (see navigation_shell.js); this page's
// template is sales_orders.xml, styled with the shared calm design (calm.scss) and ledger strip.

export const salesOrdersPage = {
    async loadSalesOrders({ silent = false } = {}) {
        // Ignore responses that arrive after a newer request (filter change or live refresh).
        const requestId = ++this.salesOrdersRequestId;
        if (!silent) {
            this.state.salesOrdersLoading = true;
        }
        try {
            const selectedWarehouse = this.state.warehouseId === "all" ? false : Number(this.state.warehouseId);
            const data = await this.orm.silent.call(
                "strategic.performance.dashboard",
                "get_sales_orders_data",
                [this.state.dateStart || false, this.state.dateEnd || false, selectedWarehouse]
            );
            if (requestId === this.salesOrdersRequestId) {
                this.state.salesOrdersData = data;
                this.state.salesOrdersLoadedAt = new Date().toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" });
            }
        } catch (error) {
            // A failed background refresh keeps the last good figures on screen.
            if (requestId === this.salesOrdersRequestId && !silent) {
                this.state.salesOrdersData = null;
            }
            console.error("Sales orders data could not be loaded", error);
        } finally {
            if (requestId === this.salesOrdersRequestId) {
                this.state.salesOrdersLoading = false;
            }
        }
    },

    // Odoo's Sales Order screens are not branch-restricted, so only Head Office opens them from here.
    openSalesOrder(row) {
        if (!this.isHeadOffice) return;
        return this.action.doAction({ type: "ir.actions.act_window", res_model: "sale.order", res_id: row.id, views: [[false, "form"]], target: "current" });
    },

    formatSalesAmount(value) {
        if (value === false || value === null || value === undefined || !Number.isFinite(Number(value))) {
            return "—";
        }
        const currency = this.state.salesOrdersData?.currency || {};
        const digits = Number.isInteger(currency.decimal_places) ? Math.max(0, Math.min(6, currency.decimal_places)) : 2;
        const formatted = Number(value).toLocaleString("en-US", { minimumFractionDigits: digits, maximumFractionDigits: digits });
        if (!currency.symbol) return formatted;
        return currency.position === "after" ? `${formatted} ${currency.symbol}` : `${currency.symbol}${formatted}`;
    },
};
