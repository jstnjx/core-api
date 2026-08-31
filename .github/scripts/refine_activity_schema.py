from pathlib import Path

path = Path("core-api/rest/UCR-core-openapi.yaml")
text = path.read_text()


def replace_once(old: str, new: str, label: str):
    global text
    count = text.count(old)
    if count != 1:
        raise SystemExit(f"{label}: expected exactly one match, found {count}")
    text = text.replace(old, new, 1)


replace_once(
    """    UserInterfaceItemType:
      description: |
        Type of the user interface item:
        - `icon`: show an icon, either a UC icon or a custom icon. Field `icon` must contain the icon identifier.
        - `text`: show text only from field `text`.
        - `media_player`: show media information from the specified media-player entity specified in `media_player_id`.  
          The specified entity_id must be part of the included entities in the activity and of type media-player.
        - `media_stream`: show a live or continuous media stream configured in the `stream` object. The Remote UI connects
          directly to the configured URI; media data is not proxied through Core.
        - `select`: show a select box with the specified options from the select entity's `options` attribute.
        - `sensor`: show sensor value from the specified sensor entity specified in the `sensor` configuration object.
      type: string
      enum:
        - icon
        - text
        - numpad
        - media_player
        - media_stream
        - select
        - sensor
""",
    """    UserInterfaceItemType:
      description: |
        Type of the user interface item:
        - `icon`: show an icon, either a UC icon or a custom icon. Field `icon` must contain the icon identifier.
        - `text`: show text only from field `text`.
        - `media_player`: show media information from the specified media-player entity specified in `media_player_id`.  
          The specified entity_id must be part of the included entities in the activity and of type media-player.
        - `select`: show a select box with the specified options from the select entity's `options` attribute.
        - `sensor`: show sensor value from the specified sensor entity specified in the `sensor` configuration object.
      type: string
      enum:
        - icon
        - text
        - numpad
        - media_player
        - select
        - sensor
    ActivityUserInterfaceItemType:
      description: |
        Type of an Activity user interface item. Supports all standard user interface item types plus:
        - `media_stream`: show a live or continuous media stream configured in the `stream` object. The Remote UI connects
          directly to the configured URI; media data is not proxied through Core.
      type: string
      enum:
        - icon
        - text
        - numpad
        - media_player
        - media_stream
        - select
        - sensor
""",
    "separate Activity item type",
)

replace_once(
    """    UserInterfaceItem:
      description: |
        A user interface item is either an icon, text, sensor value, media information from a media-player entity,
        a media stream, or a select control.
        - Icon and text items can be static or linked to a command specified in the `command` field.
        - The command object can only be used for `icon` and `text` items.
        - Default size is 1x1 if not specified.
      type: object
      properties:
        type:
          $ref: '#/components/schemas/UserInterfaceItemType'
        icon:
          $ref: '#/components/schemas/IconIdentifier'
        text:
          type: string
          minLength: 1
          maxLength: 50
        media_player_id:
          $ref: '#/components/schemas/EntityId'
        stream:
          $ref: '#/components/schemas/UserInterfaceItemMediaStream'
        select:
          $ref: '#/components/schemas/UserInterfaceItemSelect'
        sensor:
          $ref: '#/components/schemas/UserInterfaceItemSensor'
        command:
          $ref: '#/components/schemas/EntityCommand'
        location:
          $ref: '#/components/schemas/GridLocation'
        size:
          $ref: '#/components/schemas/GridItemSize'
      required:
        - type
        - location
""",
    """    UserInterfaceItem:
      description: |
        A user interface item is either an icon, text, sensor value or media information from a media-player entity.
        - Icon and text items can be static or linked to a command specified in the `command` field.
        - The command object can only be used for `icon` and `text` items.
        - Default size is 1x1 if not specified.
      type: object
      properties:
        type:
          $ref: '#/components/schemas/UserInterfaceItemType'
        icon:
          $ref: '#/components/schemas/IconIdentifier'
        text:
          type: string
          minLength: 1
          maxLength: 50
        media_player_id:
          $ref: '#/components/schemas/EntityId'
        select:
          $ref: '#/components/schemas/UserInterfaceItemSelect'
        sensor:
          $ref: '#/components/schemas/UserInterfaceItemSensor'
        command:
          $ref: '#/components/schemas/EntityCommand'
        location:
          $ref: '#/components/schemas/GridLocation'
        size:
          $ref: '#/components/schemas/GridItemSize'
      required:
        - type
        - location
    ActivityUserInterfaceItem:
      description: |
        Activity user interface item. In addition to the standard widgets, an Activity can contain a `media_stream`
        which is opened directly by Remote UI.
        - Icon and text items can be static or linked to a command specified in the `command` field.
        - The command object can only be used for `icon` and `text` items.
        - Default size is 1x1 if not specified.
      type: object
      properties:
        type:
          $ref: '#/components/schemas/ActivityUserInterfaceItemType'
        icon:
          $ref: '#/components/schemas/IconIdentifier'
        text:
          type: string
          minLength: 1
          maxLength: 50
        media_player_id:
          $ref: '#/components/schemas/EntityId'
        stream:
          $ref: '#/components/schemas/UserInterfaceItemMediaStream'
        select:
          $ref: '#/components/schemas/UserInterfaceItemSelect'
        sensor:
          $ref: '#/components/schemas/UserInterfaceItemSensor'
        command:
          $ref: '#/components/schemas/EntityCommand'
        location:
          $ref: '#/components/schemas/GridLocation'
        size:
          $ref: '#/components/schemas/GridItemSize'
      required:
        - type
        - location
""",
    "separate Activity item schema",
)

replace_once(
    """    ActivityUserInterfacePage:
      type: object
      properties:
        page_id:
          $ref: '#/components/schemas/SimpleId'
        name:
          description: Optional page name
          type: string
        background:
          description: Optional page background rendered over the Activity-wide background.
          $ref: '#/components/schemas/ActivityUserInterfaceBackground'
        grid:
          $ref: '#/components/schemas/GridSize'
        items:
          type: array
          items:
            $ref: '#/components/schemas/UserInterfaceItem'
      required:
        - page_id
        - grid
        - items
""",
    """    UserInterfacePage:
      type: object
      properties:
        page_id:
          $ref: '#/components/schemas/SimpleId'
        name:
          description: Optional page name
          type: string
        grid:
          $ref: '#/components/schemas/GridSize'
        items:
          type: array
          items:
            $ref: '#/components/schemas/UserInterfaceItem'
      required:
        - page_id
        - grid
        - items
    ActivityUserInterfacePage:
      type: object
      properties:
        page_id:
          $ref: '#/components/schemas/SimpleId'
        name:
          description: Optional page name
          type: string
        background:
          description: Optional page background rendered over the Activity-wide background.
          $ref: '#/components/schemas/ActivityUserInterfaceBackground'
        grid:
          $ref: '#/components/schemas/GridSize'
        items:
          type: array
          items:
            $ref: '#/components/schemas/ActivityUserInterfaceItem'
      required:
        - page_id
        - grid
        - items
""",
    "separate page schemas",
)

replace_once(
    """    ActivityUserInterface:
      type: object
      properties:
        background:
          description: Optional background applied to all Activity pages unless covered by a page background.
          $ref: '#/components/schemas/ActivityUserInterfaceBackground'
        pages:
          type: array
          items:
            $ref: '#/components/schemas/ActivityUserInterfacePage'
""",
    """    UserInterface:
      type: object
      properties:
        pages:
          type: array
          items:
            $ref: '#/components/schemas/UserInterfacePage'
    ActivityUserInterface:
      type: object
      properties:
        background:
          description: Optional background applied to all Activity pages unless covered by a page background.
          $ref: '#/components/schemas/ActivityUserInterfaceBackground'
        pages:
          type: array
          items:
            $ref: '#/components/schemas/ActivityUserInterfacePage'
""",
    "separate root UI schemas",
)

replace_once(
    """    ActivityUserInterfacePageUpdate:
      type: object
      properties:
        name:
          description: Optional page name
          type: string
        background:
          description: Optional page background.
          $ref: '#/components/schemas/ActivityUserInterfaceBackground'
        grid:
          $ref: '#/components/schemas/GridSize'
        items:
          description: |
            Updated user interface items. An empty array will REMOVE all items, if the property is omitted the existing
            configuration is not changed.
          type: array
          items:
            $ref: '#/components/schemas/UserInterfaceItem'
""",
    """    UserInterfacePageUpdate:
      type: object
      properties:
        name:
          description: Optional page name
          type: string
        grid:
          $ref: '#/components/schemas/GridSize'
        items:
          description: |
            Updated user interface items. An empty array will REMOVE all items, if the property is omitted the existing
            configuration is not changed.
          type: array
          items:
            $ref: '#/components/schemas/UserInterfaceItem'
    ActivityUserInterfacePageUpdate:
      type: object
      properties:
        name:
          description: Optional page name
          type: string
        background:
          description: Optional page background. Set to `null` to remove an existing page background.
          oneOf:
            - $ref: '#/components/schemas/ActivityUserInterfaceBackground'
            - type: 'null'
        grid:
          $ref: '#/components/schemas/GridSize'
        items:
          description: |
            Updated user interface items. An empty array will REMOVE all items, if the property is omitted the existing
            configuration is not changed.
          type: array
          items:
            $ref: '#/components/schemas/ActivityUserInterfaceItem'
    ActivityUserInterfaceUpdate:
      description: Activity-wide user interface properties to update. Omitted properties remain unchanged.
      type: object
      properties:
        background:
          description: Activity-wide background. Set to `null` to remove the configured background.
          oneOf:
            - $ref: '#/components/schemas/ActivityUserInterfaceBackground'
            - type: 'null'
""",
    "separate page update schemas",
)

# Remote-entity endpoints continue using only the generic user-interface models.
lines = text.splitlines(keepends=True)
current_path = ""
for i, line in enumerate(lines):
    if line.startswith("  /") and line.rstrip().endswith(":"):
        current_path = line.strip()[:-1]
    if current_path.startswith("/remotes"):
        line = line.replace(
            "#/components/schemas/ActivityUserInterfacePageUpdate",
            "#/components/schemas/UserInterfacePageUpdate",
        )
        line = line.replace(
            "#/components/schemas/ActivityUserInterfacePage",
            "#/components/schemas/UserInterfacePage",
        )
        line = line.replace(
            "#/components/schemas/ActivityUserInterface",
            "#/components/schemas/UserInterface",
        )
        lines[i] = line
text = "".join(lines)

# Add an Activity-wide PATCH operation next to GET/DELETE.
start = text.index("\n  /activities/{entityId}/ui:\n")
end = text.index("\n  /activities/{entityId}/ui/pages:\n", start)
section = text[start:end]
section = section.replace(
    "        At the moment a user interface only consists of pages.\n",
    "        The response contains Activity-wide UI properties and all configured pages.\n",
    1,
)
patch_operation = """    patch:
      tags:
        - activities
      summary: Update Activity-wide user interface properties.
      description: |
        Update one or multiple Activity-wide user interface properties. Omitted properties remain unchanged.
        Set `background` to `null` to remove the configured Activity background.
      operationId: updateActivityUi
      parameters:
        - $ref: '#/components/parameters/entity_id'
      requestBody:
        description: Activity-wide user interface properties to update.
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/ActivityUserInterfaceUpdate'
        required: true
      responses:
        '200':
          description: Successful operation
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ActivityUserInterface'
        '400':
          $ref: '#/components/responses/Err400BadRequest'
        '401':
          $ref: '#/components/responses/Err401Unauthorized'
        '403':
          $ref: '#/components/responses/Err403Forbidden'
        '404':
          $ref: '#/components/responses/Err404NotFound'
"""
if section.count("    delete:\n") != 1:
    raise SystemExit("Activity UI endpoint: delete operation not found exactly once")
section = section.replace("    delete:\n", patch_operation + "    delete:\n", 1)
text = text[:start] + section + text[end:]

path.write_text(text)

changelog = Path("core-api/rest/CHANGELOG.md")
log = changelog.read_text()
old = """### Added
- Activity-wide and per-page background image configuration.
- New Activity user interface widget `media_stream` for direct media-stream playback in Remote UI.
"""
new = """### Added
- Activity-wide and per-page background image configuration.
- New `PATCH /activities/{entityId}/ui` operation for Activity-wide user interface properties.
- New Activity user interface widget `media_stream` for direct media-stream playback in Remote UI.
"""
if log.count(old) != 1:
    raise SystemExit(f"Changelog block: expected exactly one match, found {log.count(old)}")
changelog.write_text(log.replace(old, new, 1))
