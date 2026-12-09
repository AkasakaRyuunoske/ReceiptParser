**0.12.9**
- Switched store names color to white in product catalog page
- Added DJO compliant documentation to product and dashboard views
- Added auto restart to all receipt parser containers
- Split views in separate modules
- Fixed receipt storage page layout
- Fixed toggleReadableFont in dashboard page
- Fixed modal order in products catalog
- Fixed close modal button for calendar lookup in products catalog

**0.12.8**
- Fixed receipt storage page layout
- Added all receipts DRF API endpoint
- Added DRF API documentation
- Added DJO documentation for all existing django view endpoints
- Added custom swagger css

**0.12.7**
- Added batch scanner placeholder page with remapped endpoints
- Added message pop up for Ollama connection timeout
- Various code cleaning 
- fixed a 404 at receipts_storage

**0.12.6**
- HTTP -> HTTPS
- Added cert related file types to gitignore
- Added HTTPS related to nginx, django and docker-compose configurations

**0.12.5**
- Fixed single item price display
- Added IVA handling
- Added new IVA field in ReceiptItems and Items

**0.12.4**
- Added toggle readable font button to dashboard modal

**0.12.3**
- Simplified product overview modal to a single column
- Removed image placeholder from product overview modal
- Fixed related stores display in product overview
- Fixed calendar dates display

**0.12.2**
- Added a toggle readable font button to detailed product overview modal

**0.12.1**
- Fixed product overview using generic dates instead of receipt specific

**0.12.0**
- Added missing fields to product overview modal
- *get_date_ranges_for_calendar_chart* start and end dates are now parameters 

**0.11.7**
- Added a padding-top to all pages headers

**0.11.6**
- Changed no receipts message
- Added load of input image to s3 (seaweedfs)

**0.11.5**
- Added seaweedfs to manage receipt images
- Added a test for seaweedfs s3 bucket
- Removed version from docker compose as it is ignored (produces a warning)
- Fixed date ranges not including december 

**0.11.4**
- Updated docker entrypoint script
- Changed entrypoint script: apache2 is no longer stopped from entrypoint script: now user is required to disable apache2 (or anything else using port 80) by hand
- Added autoupdater shell script

**0.11.3**
- Fixed Receipt Date/Reference fields overflowing incorrectly on certain screen resolutions

**0.11.2**
- Changed Dashboard page to make it responsive
- Changed Receipts for calendar day modal to make it more responsive 

**0.11.1**
- Various changes to Add Receipt page to make it responsive
- Many Various changes to Receipt Card to make it responsive
- Various changes to Model Input Overview component to make it responsive

**0.11.0**
- Various changes to navbar to make it responsive
- Added Fixed position to navbar

**0.10.10**
- Added product overview page

**0.10.9**
- Fixed bug when payment methods wouldn't load when receipt was loaded
- Added payment methods fixture for generic payment methods
- Added fixture to entrypoint deploy script

**0.10.8**
- Added saving of selected payment method (from hardcoded)
- Added select component to input payment method

**0.10.7**
- Added app screenshots
- Fixed dashboard's graph being too big and showing h-scroll

**0.10.6**
- Added item_price to Items to keep track of price changes for items of same category and name
- Added correct associated Products/Receipts counts to Products Catalog page
- Added handling of items with same name and category to show different prices in the product catalog
- Added correct association counts in the store modal

**0.10.5**
- Added more missing details to products catalog page according to design

**0.10.4**
- Added moodal according to "Product Catalog_ Store opened.pdf" design

**0.10.3**
- Added components/add_receipt to store all add_receipt related html components
- Added components/dashboard to store all dashboard related html components
- Added components/products_catalog to store all products_catalog related html components

**0.10.2**
- Added products catalog
- Added store cards with generic related data
- Added current version display to navbar
- Added context processor to automatically read latest version
- Changed which view handles "/" mapping from home -> dashboard
- Changed Receipt Date input type from "text" -> "datetime"

**0.10.1**
- Added dashboard_service.py and moved all dashboard related service logic there
- Added dashboard.py and moved all dashboard related view logic there
- Removed WhiteNoise dependency (unused)

**0.10.0**
- Added updated design for "Add Receipt Page"
- Added design for upcoming "Product Catalog" page 
- Added design for upcoming "Product Catalog: Store" page 
- Added design for upcoming "Product Catalog: Product Overview" page 
- Added Product Catalog page
- Changed color of dashboard sections wheat -> white

***0.9.18***
- Fixed update receipt to not load add_receipt page properly
- Added load receipt function
- Fix dashboard failing with empty db
- Added missing migration

***0.9.17***
- Added logging

***0.9.16***
- Expanded store box 180px -> 20rem
- Added pylint 

***0.9.15***
- Removed amount paid field
- Added checkbox to turn on/off inference when loading the image
- Fixed update grand total not being invoked properly
- Fixed floating point precision of graphs in dashboard page

***0.9.14***
- Added dynamic grand total calculations
- Fixed grand total float values display

***0.9.13***
- Added Monthly and Weekly Spending sections in dashboard
- Added current week spending data and chart generation

***0.9.12***
- Improved dashboard page title element
- Added Yearly Spending section

***0.9.11***
- Added total spending thresholds:
  - green: good
  - yellow: acceptable
  - red: too high
- Improved readability of item names when inserting or viewing the modal
- Changed calendar chart generation logic: Now generates dynamically a chart per year
- Fixed UP not showing up
- Added sidebar padding
- Removed icon from sidebar
- Added underline for selected page

***0.9.7***
- Added calendar chart showing total spending per day on hover
- Added modal which shows details about specific day's spending when a day in calendar chart is clicked
- Changed style of calendar tooltip to match other charts
- Fixed modal overflow
- Added close on ESC or click outside modal

***0.9.4***
- Changed dashboard charts fonts to be more readable
- Added custom tooltip

***0.9.3***
- Moved unit_price field from Items to ReceiptItems as price
- Updated all logic according to this change
- Fixed docker-compose not using .env credentials

***0.9.2***
- Added Monthly spending chart
- Changed display to a 2x2 grid

***0.9.1***
- Added Per Item spending chart

***0.9.0***
- Added two dynamic pie charts for spending per store and spending per category

***0.8.8***
- Fixed quantity being hardcoded "1" in the template
- Changed total price to now be a dynamically calculated value following QTY * UP

***0.8.7***
- Changed price related input fields to allow float numbers
- Added missing migration
- Added apache charts demo chart
- Updated requirements.txt

***0.8.6***
- Added .env support
- Added model name to be configurable from .env
- Added db credentials to be configurable from .env
- Added .env to be used by docker-compose
- Added .env to be used by django

***0.8.4***
- Changed number of visible receipt items 4 -> 10

***0.8.3***
- Fixed model's inference result saving

***0.8.2***
- Added json rendering
- Added custom jsoneditor css

- ***0.8.0***
- Changed receipt submit to correctly save items
- Changed receipt submit to update receipts
- Changed receipt submit to preserve order between new and old items
- Added qty field to relation object receiptItems

***0.7.9***
- Changed database to simplify some fields
- Added django extensions
- Added receipt reference to saved receipt fields

***0.7.7***
- Changed receipt form submit to correctly save receipt_resource relation along with some other fields

***0.7.6***
- Changed receipt_card to handle case when there are no receipts. Now creates empty New Item
- Changed receipt form: Almost able to save correctly a hand inserted receipt

***0.7.5***
- Changed entrypoint script to stop apache2 (port 80)
- Changed default database SQLite -> PostreSQL
- Updated dockerfile to include postgres service

***0.7.4***
- Fixed NPE in add receipt
- Changed load image input position to be in separate form
- Changed nginx client_max_body_size

***0.7.3***
- Removed item-controls
- Added on-hover animations for custom context menu

***0.7.2***
- Added entrypoint script

***0.7.1***
- Added basic deploy config resources

***0.7.0***
- Added context menu with following functions:
  - Delete: Deletes selected row
  - Add: Adds new receipt item after selected row
  - Soslo;
- Added highlighting for selected row which will be 
affected by action from context menu
- Added placeholders for moving elements through context menu

***0.6.11***
- Changed notes field input type="text" -> textarea

***0.6.10***
- Changed prompt.txt simplifying the instructions

***0.6.9***
- minor cleaning

***0.6.8***
- Added onclick header change location to /
- Changed input boxes for reference dates, store and notest to have correct sizes and backgrounds on receipt_card
- Changed model selection box to have correct background
- Changed index

***0.6.6***
- Changes to the receipt form

***0.6.5***
- Changed receipt card adding new button to submit
- Changed image and receipt forms to be single form
- Added new models to manage the old separation

***0.6.4***
- Added full glitch text effect css

***0.6.3***
- Added input fields to receipt card
- Added inference scripts to add_receipt_page

***0.6.2***
- Changed layout of add receipt page
- Changed image upload logic

***0.6.1***
- Added tailwindcss
- Added initial code for receipt card

***0.6.0***
- Added base html component
- Added navbar
- Added receipts page
- Added receipts storage page
- Added add receipt page
- Added add model input overview html component
- Added settings page
- Added dashboard page
- Added ui figma design

***0.5.0***
- Added icon to browser tab
- Added service to handle receipt inserting logic
- Added pretty print of inserted receipts
- Changed item_name to no longer have UNIQUE constraint 
- Changed city to no longer have UNIQUE constraint 
- Changed save receipt logic to use v0_3 db e-r
- Changed original_image_path field to ImageField type

***0.4.3***
- Added application icon (placeholder)

***0.4.2***
- Added new ReceiptItems model

***0.4.1***
- Added view of inserted Receipts
- Added a condition to reduce useless interferences on the model

***0.4.0***
- Added __str__ methods to all models
- Added insert of inference results
- Added E-R diagram ver 0_2

***0.3.1***
- Added separate files for prompt and json schema

***0.3.0***
- Added minimal usable front-end
- Added Upload -> Inference -> Display workflow working
- Added model's output as stream into fe
- Changed patchnotes format to MAJOR.MINOR.PATCH structure as per [keepchangelog](https://keepachangelog.com/en/1.1.0/)
- Changed name from patch-notes.md -> CHANGELOG.md

***0.2.0***
- Added django infrastructure
- Added file upload
- Added support for English Text MT (crucial)

***0.1.0***
- Added database design that includes entities: Receipts, Items, Stores, Payment Methods, Item Categories, Store Names
- Added mock of input workflow
- Added patch-notes 
