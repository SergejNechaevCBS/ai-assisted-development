REPORT zr_demo_open_items.

TYPES: BEGIN OF ty_item,
         order_number  TYPE c LENGTH 10,
         item_number   TYPE c LENGTH 4,
         order_qty     TYPE i,
         delivered_qty TYPE i,
       END OF ty_item.

DATA: gt_items TYPE STANDARD TABLE OF ty_item,
      gs_item  TYPE ty_item.

START-OF-SELECTION.
  PERFORM fill_synthetic_data.
  PERFORM display_open_items.

FORM fill_synthetic_data.
  CLEAR gs_item.
  gs_item-order_number = '4500000001'.
  gs_item-item_number = '0010'.
  gs_item-order_qty = 10.
  gs_item-delivered_qty = 4.
  APPEND gs_item TO gt_items.

  CLEAR gs_item.
  gs_item-order_number = '4500000002'.
  gs_item-item_number = '0010'.
  gs_item-order_qty = 10.
  gs_item-delivered_qty = 0.
  APPEND gs_item TO gt_items.

  CLEAR gs_item.
  gs_item-order_number = '4500000003'.
  gs_item-item_number = '0010'.
  gs_item-order_qty = 10.
  gs_item-delivered_qty = 10.
  APPEND gs_item TO gt_items.
ENDFORM.

FORM display_open_items.
  WRITE: / 'Order', 18 'Item', 28 'Ordered', 42 'Delivered'.
  ULINE.

  LOOP AT gt_items INTO gs_item.
    IF gs_item-delivered_qty > 0.
      CONTINUE.
    ENDIF.

    WRITE: / gs_item-order_number, 18 gs_item-item_number,
             28 gs_item-order_qty, 42 gs_item-delivered_qty.
  ENDLOOP.
ENDFORM.
