# Graph Report - strategic_management  (2026-12-03)

## Corpus Check
- 145 files · ~180,123 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 85 file(s) not represented in the graph (top: .xml 44, .scss 24, .feature 15)

## Summary
- 3102 nodes · 6271 edges · 161 communities (28 shown, 133 thin omitted)
- Extraction: 99% EXTRACTED · 1% INFERRED · 0% AMBIGUOUS · INFERRED: 58 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Branch Tasks and Staffing Core
- KPI Periods and Scheduling
- Inventory and POS KPI Sources
- Supplier Delivery KPI Source
- Purchase Goal KPI Sources
- Goal Monitoring Live View
- Branch Task Model
- Inventory Control Objectives
- Business Goals Screen (JS)
- Staffing Tests
- Navigation Shell (JS)
- KPI Engine Reporting Tests
- Sidebar Pages and Constants
- Business Goals Tests
- Inventory Goal Template Tests
- Staffing Model
- KPI Baseline and KR Target Tests
- Purchase Budget Goal Tests
- Purchase Dashboard Acceptance
- Branch Report Model
- Department Dashboard Tests
- POS Recipe Lot Tests
- Employee Security Tests
- Sales and Finance Goal Tests
- Admin Console
- Business Overview Figures
- KPI Manual Measurement
- Objective Lifecycle Tests
- Branch Manager POS Security
- Supplier Performance Tests
- Purchase Quantity Goal Tests
- Admin Role Tests
- Strategy Model Tests
- Operational Chain Tests
- Purchase Goal Template Tests
- Purchase Monitoring Tests
- KPI Dashboard Model
- Goal Setup KPI Reuse
- KPI Evaluation Model
- Sales Monitoring Tests
- README and Phase 5 Docs
- Branch Overview Roles
- Supplier Delivery Adapter Tests
- Department Access Tests
- Employee Evaluation Sync
- Objective Request Tests
- User Access Rules
- Goal Setup Wording
- Goal Progress Semantics
- Overview Status Extras
- People Overview
- Branch Operations Tests
- Inventory Monitoring Tests
- Kpi Work Request
- Branch Reports Tests
- Goal Workflow Tests
- Kpi Measurement Tests
- Branch Dashboard Tests
- Measurement Units Tests
- Branch Objectives
- Company Report
- Department Access Model
- Kpi Work Request (2)
- Settings
- Employee Dashboard Tests
- Employee Management Tests
- Business Goals
- Admin Console Tests
- Branch Objectives Tests
- Branch Tasks Tests
- Kpi Accounting Source Adapter Tests
- Kpi Inventory Flow Adapter Tests
- Business Overview Purchasing
- Goal Setup Payload
- Live Refresh Hooks
- Live Refresh Mixin
- Branch Proposals Tests
- People Dashboard Tests
- Kpi Target
- Kpi Purchase Inventory Source Adapter Tests
- Pos Recipe Stock
- Kpi Pos Source Adapter Tests
- Kpi Scheduled Actions Tests
- Overview Dashboard Tests
- Kpi Baseline
- Cafe Measures Tests
- Branch Operations
- Strategy
- Business Overview Inventory
- Stock Count Plan
- Strategy (2)
- Admin Proposals Tests
- Goal Progress Semantics Tests
- Inventory Dashboard Tests
- Workflow Gaps Tests
- Kpi Scheduler
- Okr
- Navigation Context Tests
- Settings Tests
- Achievement Report
- Objective Requests
- Purchase Order Confirmation
- App Goal Strip
- Branch Manager Security Tests
- Goal Setup (2)
- Control Panel Back
- Strategic Dashboard
- Head Office Dashboard Tests
- App Dependencies
- Pos Recipe Stock (2)
- Company Report Tests
- Objective Completion Readiness Tests
- Strategy Tests
- Department Access
- Period Reports
- Purchase Delivery Baseline
- Strategy (4)
- Kpi Source Adapter
- Strategic Branch Dashboard
- Strategic Employee Dashboard
- Back Button
- Employees
- Kpi Receipt Refresh
- Stock Warehouse
- Admin
- Goal Setup (3)
- Kpi Work Request (6)
- Res Users
- Live Refresh
- Live Refresh (2)
- Live Refresh (3)
- Live Refresh (4)
- Live Refresh (5)
- Live Refresh (6)
- Live Refresh (7)
- Live Refresh (8)
- Live Refresh (9)
- Live Refresh (10)
- Live Refresh (11)

## God Nodes (most connected - your core abstractions)
1. `BusinessGoalsAction` - 86 edges
2. `StrategyFixture` - 49 edges
3. `TestStaffing` - 45 edges
4. `StrategicNavigationShell` - 44 edges
5. `TestKpiWorkRequest` - 44 edges
6. `TestStrategicKpiBaseline` - 40 edges
7. `source_result()` - 39 edges
8. `StrategicBranchTask` - 37 edges
9. `StrategicGoalSetup` - 36 edges
10. `TestDepartmentDashboards` - 35 edges

## Surprising Connections (you probably didn't know these)
- `_validate_calculation_contract()` --calls--> `unit_price_unit()`  [EXTRACTED]
  models/kpi.py → services/kpi_sources/common.py
- `Supplier On-Time Delivery (OTD) KPI` --conceptually_related_to--> `KPI source services (services/kpi_sources)`  [INFERRED]
  tests/Phase5_Operational_Acceptance_Status_2026-10-16.md → README.md
- `TestStrategicKpiAccountingSourceAdapter` --conceptually_related_to--> `KPI source services (services/kpi_sources)`  [INFERRED]
  tests/Phase5_Regression_Evidence_2026-10-17.md → README.md
- `TestStrategicKpiPurchaseInventorySourceAdapter` --conceptually_related_to--> `KPI source services (services/kpi_sources)`  [INFERRED]
  tests/Phase5_Regression_Evidence_2026-10-17.md → README.md
- `Ordered vs received quantity distinction` --conceptually_related_to--> `Security roles and access rights`  [INFERRED]
  tests/Phase5_Regression_Evidence_2026-10-17.md → README.md

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Phase 5 release gates (open reconciliation and financial gates)** — tests_phase5_operational_acceptance_status_2026_10_16_operational_source_reconciliation, tests_phase5_operational_acceptance_status_2026_10_16_financial_kpi_gate, tests_phase5_operational_acceptance_status_2026_10_16_supplier_otd, tests_phase5_regression_evidence_2026_10_17_pos_source_reconciliation [EXTRACTED 1.00]
- **KPI source adapter regression tests** — readme_kpi_sources, tests_phase5_regression_evidence_2026_10_17_teststrategickpipurchaseinventorysourceadapter, tests_phase5_regression_evidence_2026_10_17_teststrategickpiaccountingsourceadapter, tests_phase5_regression_evidence_2026_10_17_testpurchasedashboardacceptance [INFERRED 0.85]

## Communities (161 total, 133 thin omitted)

### Community 1 - "Branch Tasks and Staffing Core"
Cohesion: 0.04
Nodes (14): StrategicObjectiveAchievement, StrategicAdminAudit, StrategicTaskBlocker, StrategicTaskDeadlineExtension, StrategicDepartment, StrategicKpiTargetMeasurements, StrategicKpiWorkProposalKeyResult, StrategicObjectiveDueDates (+6 more)

### Community 2 - "KPI Periods and Scheduling"
Cohesion: 0.06
Nodes (4): reporting_periods(), StrategicKpiReportingSchedule, TestKpiTimeWindowAndFrequency, TestKpiWorkRequest

### Community 3 - "Inventory and POS KPI Sources"
Cohesion: 0.07
Nodes (36): _number(), collect_accounting_result(), _collect_overdue_supplier_bills(), reporting_period_utc(), source_result(), validate_scope(), _collect_count_difference(), _collect_count_plan_completion() (+28 more)

### Community 4 - "Supplier Delivery KPI Source"
Cohesion: 0.06
Nodes (27): convert_quantity(), record_refs(), record_tokens(), unit_price_unit(), units_compatible(), validate_unit_price_contract(), minimum_stock_rules(), net_pos_sales() (+19 more)

### Community 5 - "Purchase Goal KPI Sources"
Cohesion: 0.06
Nodes (30): facts_for(), overdue_supplier_bills(), quantity_to_product_uom(), validate_product_contract(), valued_waste(), waste_move_cost(), _branch_purchase_domain(), _collect_completed_supplier_receipts() (+22 more)

### Community 6 - "Goal Monitoring Live View"
Cohesion: 0.06
Nodes (12): _bar_rows(), _interval_label(), _parse_time(), StrategicGoalSetupMonitoring, units(), value_of(), rows(), grouped() (+4 more)

### Community 8 - "Inventory Control Objectives"
Cohesion: 0.06
Nodes (5): StrategicKpiDefinition, StrategicKpiDefinitionVersion, _validate_calculation_contract(), at(), TestInventoryControlObjectives

### Community 12 - "KPI Engine Reporting Tests"
Cohesion: 0.10
Nodes (5): TestStrategicKpiDefinitionVersioning, TestStrategicKpiEngine, TestStrategicKpiReportingViews, TestStrategicKpiRoleDashboards, TestStrategicKpiSecurity

### Community 13 - "Sidebar Pages and Constants"
Cohesion: 0.08
Nodes (31): ADMIN_SIDEBAR, BRANCH_SIDEBAR, BRANCH_SIDEBAR_MORE, CHART_COLORS, CONFIG_GROUPS, DATA_CHANGED, EMPLOYEE_SIDEBAR, HEAD_OFFICE_PEOPLE_TABS (+23 more)

### Community 15 - "Inventory Goal Template Tests"
Cohesion: 0.12
Nodes (4): at(), TestInventoryGoalTemplates, TestInventoryMeasurements, TestToleranceRule

### Community 16 - "Staffing Model"
Cohesion: 0.10
Nodes (4): _is_head_office(), _manager_branch(), StrategicPerformanceDashboardStaffing, StrategicStaffingRequest

### Community 27 - "KPI Manual Measurement"
Cohesion: 0.07
Nodes (4): StrategicKpiEvaluationMeasurement, StrategicKpiMeasurement, StrategicKpiMeasurementReview, StrategicKpiMeasurementRevision

### Community 28 - "Objective Lifecycle Tests"
Cohesion: 0.16
Nodes (3): TestBranchAlignment, TestObjectiveLifecycle, TestPrimaryObjectiveDesignation

### Community 33 - "Strategy Model Tests"
Cohesion: 0.13
Nodes (11): StrategyFixture, TestActiveCoreImmutability, TestBranchCannotEditKpi, TestBranchCannotSelfApprove, TestBranchIsolation, TestDeadlinePropagation, TestHeadOfficeApproval, TestMissingKrDataNotEvaluated (+3 more)

### Community 41 - "README and Phase 5 Docs"
Cohesion: 0.11
Nodes (21): Business Goals screen, Goal setup and approval workflow (goal_setup.py), KPI dashboards (hidden Strategy & KPIs menu), KPI source services (services/kpi_sources), Strategic Management screen (navigation_shell), Security roles and access rights, strategic_management module, strategic.performance.dashboard model (+13 more)

### Community 45 - "Employee Evaluation Sync"
Cohesion: 0.22
Nodes (3): TestKeyResultSinglePrimaryKpi, TestObjectiveScoring, TestPhase1Regression

### Community 49 - "Goal Progress Semantics"
Cohesion: 0.14
Nodes (5): attainment_tone(), measure_bar(), target_bounds(), usage_tone(), TestGoalProgressRules

### Community 54 - "Kpi Work Request"
Cohesion: 0.14
Nodes (3): _proposable(), StrategicKpiWorkProposal, _to_hours()

### Community 58 - "Branch Dashboard Tests"
Cohesion: 0.11
Nodes (3): TestAchievementReports, TestBranchManagerDashboard, TestPeriodReports

### Community 68 - "Business Goals"
Cohesion: 0.20
Nodes (6): AREA_ICONS, NEXT_STEP, SECTIONS, dashboardHelpers, PERSPECTIVE_LABELS, settingsPage

### Community 74 - "Business Overview Purchasing"
Cohesion: 0.16
Nodes (8): StrategicPerformanceDashboardPurchasingOverview, effective_datetime(), lines_for(), order_amount(), order_date(), received_lines(), sort_recent(), to_company_currency()

### Community 75 - "Goal Setup Payload"
Cohesion: 0.17
Nodes (3): goal_shown_in(), StrategicGoalSetupPayload, _waiting_bar()

### Community 76 - "Live Refresh Hooks"
Cohesion: 0.12
Nodes (7): AccountMove, MrpBomLine, PurchaseOrder, PurchaseOrderLine, StockQuant, StockWarehouseOrderpoint, StrategicKpiTarget

### Community 77 - "Live Refresh Mixin"
Cohesion: 0.21
Nodes (6): LiveRefreshMixin, notify_data_changed(), _patch_live_refresh(), create(), unlink(), write()

### Community 80 - "Kpi Target"
Cohesion: 0.17
Nodes (3): StrategicKpiTarget, _matches_context(), _record_id()

### Community 92 - "Strategy (2)"
Cohesion: 0.18
Nodes (4): StrategicObjectivePrimaryHistory, StrategicObjectiveReview, StrategicObjectiveRevision, StrategicPlan

### Community 133 - "Employees"
Cohesion: 0.40
Nodes (3): TASK_MODEL, employeesPage, tasksPage

### Community 139 - "Admin"
Cohesion: 0.50
Nodes (3): adminPage, SECTION_LOADS, WORK_KINDS

## Knowledge Gaps
- **5 isolated node(s):** `strategic.performance.dashboard model`, `Goal setup and approval workflow (goal_setup.py)`, `KPI dashboards (hidden Strategy & KPIs menu)`, `Tracing a problem (xml -> js -> orm.call -> models)`, `Waste categories: Spoilage/Expiry and Damaged Goods`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1074 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **133 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `TestStaffing` connect `Staffing Tests` to `Shared Python Imports`?**
  _High betweenness centrality (0.049) - this node is a cross-community bridge._
- **What connects `strategic.performance.dashboard model`, `Goal setup and approval workflow (goal_setup.py)`, `KPI dashboards (hidden Strategy & KPIs menu)` to the rest of the system?**
  _5 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Shared Python Imports` be split into smaller, more focused modules?**
  _Cohesion score 0.029614325068870524 - nodes in this community are weakly interconnected._
- **Why does `StrategicObjective` connect `Strategy` to `Strategy (6)`, `Strategy (7)`, `Strategy (8)`, `Strategy (2)`, `Strategy (3)`, `Strategy (4)`, `Strategy (5)`?**
  _High betweenness centrality (0.041) - this node is a cross-community bridge._
- **Should `Branch Tasks and Staffing Core` be split into smaller, more focused modules?**
  _Cohesion score 0.03508771929824561 - nodes in this community are weakly interconnected._
- **Why does `TestPurchaseBudgetGoal` connect `Purchase Budget Goal Tests` to `Shared Python Imports`?**
  _High betweenness centrality (0.038) - this node is a cross-community bridge._
- **Should `KPI Periods and Scheduling` be split into smaller, more focused modules?**
  _Cohesion score 0.057971014492753624 - nodes in this community are weakly interconnected._