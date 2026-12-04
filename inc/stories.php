<?php
/**
 * Client Stories: custom post type, taxonomies, fields, helpers.
 * Registered in code so it is version controlled. (Custom Post Type UI is not needed for this.)
 *
 * @package dermatex
 */

defined( 'ABSPATH' ) || exit;

add_action( 'init', function () {
	register_post_type( 'dx_story', array(
		'labels'          => array(
			'name'          => __( 'Client Stories', 'dermatex' ),
			'singular_name' => __( 'Client Story', 'dermatex' ),
			'menu_name'     => __( 'Client Stories', 'dermatex' ),
			'all_items'     => __( 'All Client Stories', 'dermatex' ),
			'add_new'       => __( 'Add New Story', 'dermatex' ),
			'add_new_item'  => __( 'Add New Client Story', 'dermatex' ),
			'edit_item'     => __( 'Edit Client Story', 'dermatex' ),
			'search_items'  => __( 'Search Stories', 'dermatex' ),
			'not_found'     => __( 'No stories found.', 'dermatex' ),
		),
		'public'          => true,
		'show_in_rest'    => true,
		'menu_icon'       => 'dashicons-heart',
		'menu_position'   => 21,
		'has_archive'     => false,
		'rewrite'         => array( 'slug' => 'stories', 'with_front' => false ),
		'supports'        => array( 'title', 'editor', 'excerpt', 'thumbnail', 'revisions', 'page-attributes', 'custom-fields' ),
	) );

	$tax = array( 'public' => false, 'show_ui' => true, 'show_in_rest' => true, 'show_admin_column' => true, 'hierarchical' => true, 'rewrite' => false );
	register_taxonomy( 'dx_story_audience', 'dx_story', $tax + array( 'labels' => array( 'name' => __( 'Audience', 'dermatex' ), 'singular_name' => __( 'Audience', 'dermatex' ) ) ) );
	register_taxonomy( 'dx_story_treatment', 'dx_story', $tax + array( 'labels' => array( 'name' => __( 'Treatments', 'dermatex' ), 'singular_name' => __( 'Treatment', 'dermatex' ) ) ) );

	foreach ( array( 'dx_has_story', 'dx_condition', 'dx_quote', 'dx_video', 'dx_release' ) as $key ) {
		register_post_meta( 'dx_story', $key, array( 'type' => 'string', 'single' => true, 'show_in_rest' => true, 'auth_callback' => function () { return current_user_can( 'edit_posts' ); } ) );
	}
	foreach ( array( 'dx_before', 'dx_after' ) as $key ) {
		register_post_meta( 'dx_story', $key, array( 'type' => 'integer', 'single' => true, 'show_in_rest' => true, 'auth_callback' => function () { return current_user_can( 'edit_posts' ); } ) );
	}

	// Starter terms, added once.
	if ( ! get_option( 'dx_story_terms_v1' ) ) {
		foreach ( array( 'Men', 'Women' ) as $t ) { if ( ! term_exists( $t, 'dx_story_audience' ) ) { wp_insert_term( $t, 'dx_story_audience' ); } }
		foreach ( array( 'Hair Systems', 'Scalp Micropigmentation', 'Medical', 'Hair Additions', 'Extensions' ) as $t ) { if ( ! term_exists( $t, 'dx_story_treatment' ) ) { wp_insert_term( $t, 'dx_story_treatment' ); } }
		update_option( 'dx_story_terms_v1', 1 );
	}
}, 5 );

/**
 * Secure Custom Fields group (works with SCF / ACF).
 */
add_action( 'acf/init', function () {
	if ( ! function_exists( 'acf_add_local_field_group' ) ) {
		return;
	}
	acf_add_local_field_group( array(
		'key'      => 'group_dx_story',
		'title'    => 'Client story details',
		'location' => array( array( array( 'param' => 'post_type', 'operator' => '==', 'value' => 'dx_story' ) ) ),
		'position' => 'acf_after_title',
		'fields'   => array(
			array( 'key' => 'field_dx_release', 'name' => 'dx_release', 'label' => 'Client release on file', 'type' => 'true_false', 'ui' => 1, 'instructions' => 'Required. The story only appears on the site when the client has signed a photo and story release.', 'default_value' => 0 ),
			array( 'key' => 'field_dx_has_story', 'name' => 'dx_has_story', 'label' => 'Show a full story page', 'type' => 'true_false', 'ui' => 1, 'instructions' => 'Off: the client appears in the gallery only. On: the gallery links to this page. Use it when you have a real story to tell.', 'default_value' => 0 ),
			array( 'key' => 'field_dx_before', 'name' => 'dx_before', 'label' => 'Before photo', 'type' => 'image', 'return_format' => 'id', 'preview_size' => 'medium', 'library' => 'all' ),
			array( 'key' => 'field_dx_after', 'name' => 'dx_after', 'label' => 'After photo', 'type' => 'image', 'return_format' => 'id', 'preview_size' => 'medium', 'library' => 'all', 'instructions' => 'With both photos, visitors get a drag-to-compare slider. With neither, the Featured image is used.' ),
			array( 'key' => 'field_dx_condition', 'name' => 'dx_condition', 'label' => 'Short label', 'type' => 'text', 'instructions' => 'For example: Male pattern baldness, Chemotherapy.' ),
			array( 'key' => 'field_dx_quote', 'name' => 'dx_quote', 'label' => 'Pull quote', 'type' => 'text', 'instructions' => 'One line, in the client’s words, shown on the gallery card.' ),
			array( 'key' => 'field_dx_video', 'name' => 'dx_video', 'label' => 'YouTube video', 'type' => 'text', 'instructions' => 'Optional. Paste a YouTube link or video ID from the @dermatexoc channel.' ),
		),
	) );
} );

/**
 * Helpers.
 */
function dermatex_story( $id = null ) {
	$id  = $id ?: get_the_ID();
	$vid = trim( (string) get_post_meta( $id, 'dx_video', true ) );
	if ( preg_match( '~(?:v=|youtu\.be/|embed/)([A-Za-z0-9_-]{11})~', $vid, $m ) ) {
		$vid = $m[1];
	} elseif ( ! preg_match( '~^[A-Za-z0-9_-]{11}$~', $vid ) ) {
		$vid = '';
	}
	return array(
		'id'        => $id,
		'name'      => get_the_title( $id ),
		'has_story' => '1' === (string) get_post_meta( $id, 'dx_has_story', true ),
		'release'   => '1' === (string) get_post_meta( $id, 'dx_release', true ),
		'before'    => (int) get_post_meta( $id, 'dx_before', true ),
		'after'     => (int) get_post_meta( $id, 'dx_after', true ),
		'photo'     => (int) get_post_thumbnail_id( $id ),
		'condition' => (string) get_post_meta( $id, 'dx_condition', true ),
		'quote'     => (string) get_post_meta( $id, 'dx_quote', true ),
		'video'     => $vid,
	);
}

/** Compare slider, or a single photo (with lightbox unless $link is given). */
function dermatex_story_media( array $s, $link = '' ) {
	if ( $s['before'] && $s['after'] ) {
		$name = $s['name'];
		return render_block( array(
			'blockName'    => 'dermatex/compare',
			'attrs'        => array(
				'beforeId'  => $s['before'],
				'beforeUrl' => (string) wp_get_attachment_url( $s['before'] ),
				'beforeAlt' => $name . ' before hair replacement',
				'afterId'   => $s['after'],
				'afterUrl'  => (string) wp_get_attachment_url( $s['after'] ),
				'afterAlt'  => $name . ' after hair replacement',
				'caption'   => 'Drag to compare',
			),
			'innerBlocks'  => array(),
			'innerHTML'    => '',
			'innerContent' => array(),
		) );
	}
	if ( $s['photo'] ) {
		$img = wp_get_attachment_image( $s['photo'], 'large', false, array( 'alt' => $s['name'] . ', Dermatex client', 'loading' => 'lazy' ) );
		if ( $link ) {
			return '<figure class="wp-block-image size-large dx-tile__img"><a href="' . esc_url( $link ) . '">' . $img . '</a></figure>';
		}
		return do_blocks( '<!-- wp:image {"id":' . (int) $s['photo'] . ',"sizeSlug":"large","linkDestination":"none","lightbox":{"enabled":true},"className":"dx-tile__img"} --><figure class="wp-block-image size-large dx-tile__img">' . $img . '</figure><!-- /wp:image -->' );
	}
	return '';
}

/** A story marked "no full page" never gets its own URL: send it to the gallery. */
add_action( 'template_redirect', function () {
	if ( is_singular( 'dx_story' ) && ! is_preview() ) {
		$s = dermatex_story( get_queried_object_id() );
		if ( ! $s['has_story'] ) {
			wp_safe_redirect( home_url( '/stories/' ), 301 );
			exit;
		}
	}
} );

/** Fields are edited in the Client story details box; hide WordPress's raw Custom Fields box. */
add_action( 'add_meta_boxes', function () {
	remove_meta_box( 'postcustom', 'dx_story', 'normal' );
}, 20 );
