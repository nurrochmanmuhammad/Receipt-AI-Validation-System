## Phase 1: Core Layout, Navigation, and Admin Configuration ✅
- [x] Build the main app layout with sidebar navigation (Admin/Business User roles)
- [x] Create Admin page for managing extraction attributes (CRUD for fields)
- [x] Create Admin page for defining business validation rules (campaign dates, required products, min amounts)
- [x] Set up SQLite database models for attributes, rules, and parsed receipts
- [x] Implement state management for admin configuration

## Phase 2: Receipt Upload, Parsing, and Results Display ✅
- [x] Build the Business User upload interface (Step 1: Upload & Parse)
- [x] Implement receipt image upload with preview
- [x] Create the AI parsing logic using configurable API key (Gemini)
- [x] Store parsed results in SQLite database
- [x] Display raw JSON results with download options (JSON & CSV)

## Phase 3: Business Validation Workflow and Final Polish ✅
- [x] Build the validation results screen (Step 2: Review & Validate)
- [x] Implement validation engine (campaign period, required products, min purchase amount)
- [x] Create clear workflow transition from parsing to validation
- [x] Add visual feedback for validation pass/fail with detailed results
- [x] Final UI polish and navigation refinement

## Design Direction
- Clean, modern style inspired by Linear/Stripe
- White sidebar with border-right, indigo-600 accent color
- Bordered cards on gray-50 background
- Clear step indicators for the business user workflow
- Flat surfaces, strong typography, minimal chrome
